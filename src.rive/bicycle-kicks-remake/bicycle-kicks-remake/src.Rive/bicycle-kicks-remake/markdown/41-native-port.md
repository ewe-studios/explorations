# What changed when the park became a native game

A game has to decide what happens next. Our first Rust renderer could replay a kick. Sunbreak Park can decide whether your next kick gets saved. The difference starts before the GPU receives any work.

![The native street and its menu drawn into the game image](../media/native-menu.png)

Imagine giving someone a photograph of a chessboard. They can draw every piece, yet the picture tells them very little about whose turn comes next. Our renderer had the same problem. Its picture contains the ball and the striker. Its pose data leaves out the defender's remembered target and time until the next challenge.

## Which project are we reading?

| Artifact | Who chooses the next action? | What can we establish? |
|---|---|---|
| Supplied export in the offline player | The exported content under its host | Visible behavior and the [inspected shader interfaces](03-shaders.md) |
| Editable Rive CLI game | Our Luau rules under Rive callbacks | Exact code for the remake |
| Rust shader exercise | A caller chooses a snapshot or replay | A known pose reaches a GPU image |
| Native game | Rust rules under a winit event loop | Actions, simulation, drawing, sound and presentation work together |

Keep that distinction when reading a constant. The defender timings below belong to our game. A matching pose cannot recover the original author's decision rules.

```mermaid
flowchart LR
  A[Supplied game] -->|observe| B[Design decisions]
  B --> C[Editable Rive remake]
  C -->|packed pose| D[Frame exercise]
  C -->|rules adapted| E[Native game]
  F[Scene shaders and mesh assets] --> C
  F --> D
  F --> E
```

## Read the old host from the outside in

Start at a callback. A callback is a function you provide so somebody else can call it at the right moment.

`Park.luau` lines 63–72

```luau
M.advance(g,dt)
    return true
end
return function(): Node<any>
    local g=M.new()
    g.init,g.advance,g.draw=init,advance,draw
    g.keyboardEvent=key
    g.pointerDown,g.pointerMove,g.pointerUp,g.pointerExit=down,move,up,up
    return g
end
```

Rive owns the surrounding frame. Inside it, Field selects a pipeline, a prepared recipe for turning vertices into colored pixels. The images may still be loading. Binding waits for both widths and changes when the pipeline changes.

`Field.luau` lines 77–91

```luau
function F.draw(g:any,r:Renderer)
    local f=g.field
    if not f then return end
    local pipeline=if g.intro then f.avenue else f.pipeline
    if f.current~=pipeline then
        if f.day.width==0 or f.night.width==0 then return end
        f.group=GPUBindGroup.new({
            layout=pipeline:getBindGroupLayout(0),
            ubos={{slot=0,buffer=f.params}},
            textures={{slot=1,view=f.day:view()},{slot=2,view=f.night:view()}},
            samplers={{slot=3,sampler=GPUSampler.new({min='linear',mag='linear'})}},
        })
        f.current=pipeline
    end
```

A bind group is a numbered bundle of resources. Think of plugging four cables into matching sockets. The shader expects the pose, two images and the sampling rule in that order. A sampler specifies how to read between neighboring image pixels.

`Field.luau` lines 92–108

```luau
F.pack(g,f.data)
    f.params:write(f.data)
    local pass:GPURenderPass=f.target:beginRenderPass({
        color={{loadOp='clear',storeOp='store',clearColor={.04,.09,.14,1}}},
        depthStencil={view=f.depthView,depthLoadOp='clear',depthClearValue=1,depthStoreOp='discard'},
    })
    pass:setPipeline(pipeline)
    pass:setBindGroup(0,f.group)
    local meshes=if g.intro then {f.street,f.walk} else {f.ground,f.kids}
    for _,m in ipairs(meshes) do
        pass:setVertexBuffer(0,m.vb)
        pass:setIndexBuffer(m.ib,'uint16')
        pass:drawIndexed(m.count,if m==f.kids then 16 elseif m==f.walk then 6 else 1)
    end
    pass:finish()
    r:drawImage(f.target.image,ImageSampler('clamp','clamp','bilinear'),'srcOver',1)
end
```

Follow the last call carefully. A 3D pass has produced an image. The Rive renderer can place that image among other drawings. It can add paths and text without knowing which ankle bent to produce the picture. [The renderer chapters](15-compositing.md) and [the Rust exercise](16-wgpu.md) explain the boundary.

## Give the exercise a clock and a window

The earlier exercise fixes the size of a snapshot. Find its frame contract and the wait inside its timing path.

`design/shader-check/src/main.rs` lines 133–140

```rust
if let Ok(path) = std::env::var("MATCH_FRAME") {
    let data = std::fs::read(path).unwrap();
    assert_eq!(data.len(), 304);
    f = data
        .chunks_exact(4)
        .map(|v| f32::from_le_bytes(v.try_into().unwrap()))
        .collect();
}
```

`design/shader-check/src/main.rs` lines 219–240

```rust
if let Ok(raw) = std::env::var("FRAME_COUNT") {
    let n: usize = raw.parse().expect("FRAME_COUNT needs a positive integer");
    assert!(n > 0);
    let mut samples = vec![];
    for i in 0..n + 3 {
        let start = std::time::Instant::now();
        let mut commands = d.create_command_encoder(&Default::default());
        draw(&mut commands);
        q.submit([commands.finish()]);
        d.poll(PollType::wait_indefinitely()).unwrap();
        if i >= 3 {
            samples.push(start.elapsed().as_secs_f64() * 1000.);
        }
    }
    samples.sort_by(f64::total_cmp);
    println!(
        "{} synchronized frames, median {:.2} ms, p95 {:.2} ms",
        n,
        samples[n / 2],
        samples[(n * 95).div_ceil(100) - 1]
    );
}
```

Waiting makes the completed work observable to a test. A wait after every live draw would stop the CPU preparing the next picture while the GPU finishes this one. The application instead requests another redraw and lets presentation regulate progress.

```mermaid
sequenceDiagram
  participant OS as Window system
  participant A as App
  participant G as Game
  participant R as Renderer
  OS->>A: Resume
  A->>R: Create device and scenes
  OS->>A: Input and redraw
  A->>G: Apply actions
  loop Each complete time step
    A->>G: Advance
  end
  A->>A: Play pending sounds
  A->>R: Draw latest state
  R->>OS: Present
  A->>OS: Request redraw while visible
```

`native/src/main.rs` lines 282–302

```rust
fn resumed(&mut self, event_loop: &ActiveEventLoop) {
    if self.window.is_some() {
        return;
    }
    let attrs = Window::default_attributes()
        .with_title("Sunbreak Park   /   4v4")
        .with_inner_size(LogicalSize::new(1024, 576))
        .with_min_inner_size(LogicalSize::new(480, 270));
    let w = Arc::new(event_loop.create_window(attrs).unwrap());
    self.gpu = Some(render::Renderer::new(w.clone()));
    self.audio = audio::Audio::new();
    self.pads = Gilrs::new()
        .map_err(|e| eprintln!("Controller backend: {e}"))
        .ok();
    if let Some(p) = &self.pads {
        eprintln!("Controllers: {}", p.gamepads().count());
    }
    self.last = Instant::now();
    self.started = self.last;
    self.window = Some(w.clone());
    w.request_redraw();
```

The shared window handle lets the renderer retain a reference while the application keeps receiving events. The requested logical size describes desktop units. A display can use several physical pixels for each unit. [Fitting the image](44-native-hud.md) uses those physical dimensions.

`native/src/main.rs` lines 245–278

```rust
fn redraw(&mut self, event_loop: &ActiveEventLoop) {
    self.controls();
    let now = Instant::now();
    let delta = now.duration_since(self.last).as_secs_f32().min(0.1);
    self.last = now;
    let mut snap = None;
    if self.smoke {
        snap = self.smoke_step(event_loop);
    }
    if self.screen {
        snap = Some("sunbreak.png");
        self.screen = false;
    }
    self.elapsed += if self.smoke { 1. / 60. } else { delta };
    while self.elapsed >= DT {
        self.game.step();
        self.elapsed -= DT;
    }
    if let Some(a) = &mut self.audio {
        a.update(
            self.game.muted || self.game.paused || !self.focused,
            &self.game.sounds,
        );
    }
    self.game.sounds.clear();
    let w = self.window.as_ref().unwrap();
    self.gpu
        .as_mut()
        .unwrap()
        .draw(&self.game, self.pad, w, snap);
    self.frames += 1;
    if !self.hidden {
        w.request_redraw();
    }
```

Read the fields as three lifetimes. The window and graphics device survive many matches. The game holds possession and scores across frames. A screenshot request and the queued sounds belong to one redraw. Clear the sound list only after consuming it or a goal becomes silent.

## How the build fits together

| Dependency | Responsibility | Consequence of the choice |
|---|---|---|
| winit and gilrs | Window events and gamepad polling | Different devices can request one action |
| glam | Two-component vectors | Rules can work in field units |
| wgpu and pollster | GPU abstraction and waiting during setup | Device creation can finish before the first draw |
| bytemuck | View compatible numeric storage as bytes | Layout must agree with the shader |
| image and fontdue | Decode images and rasterize glyphs | Startup prepares reusable texture data |
| rodio | Play buffered clips | Sound can continue between redraws |

**Key insight.** The most portable piece was the agreement about a picture. That small interface let us replace the host in stages. The native executable consumes its own compiled assets and shaders. It never needs a running Rive instance to decide a tackle.

Try restoring a match from the nineteen rows alone. Where would you find the current button charge, the intended pass receiver or the goalkeeper's next decision? Check your answer against [the simulation](42-native-game.md). For the memory layout follow [the GPU chapter](43-native-gpu.md).
