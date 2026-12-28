# Turn a frame renderer into a windowed game

A still image answers a narrow question. Can wgpu draw the park from one match snapshot? A player also needs a window that survives resizing, timely input, advancing rules and readable controls. This chapter gives a design for that application. The executable in [the Rust exercise](16-wgpu.md) produces images, raw replay streams and timing samples. This chapter preserves the original proposal. Compare it with [the implemented native port](41-native-port.md) and [its three passes](44-native-hud.md).

Use the installed `wgpu-30.0.2` sources for the interface. The example paths below refer to the sibling `../wgpu` checkout at `a3105e5b`. Its examples use winit, a library that receives operating system events and manages windows.

## Separate the game from its window

Imagine closing a photo album halfway through a match. When you open it, you still expect the same score. A window is a place to show the picture. The match owns the score. Resizing the window can change where the picture fits without changing the score or moving a defender.

For a concrete test, hold a score of two goals to one. Make the window narrow, minimize it, then restore it. The first visible score should still read two to one if the game was paused. A new kickoff would expose an accidental reset in the window code.

## Split the program by lifetime

Start with the responsibilities in `Park.luau:66–71`.

```luau
return function(): Node<any>
    local g=M.new()
    g.init,g.advance,g.draw=init,advance,draw
    g.keyboardEvent=key
    g.pointerDown,g.pointerMove,g.pointerUp,g.pointerExit=down,move,up,up
    return g
```

Keep a match object for scores, players, timers and ball movement. It should accept actions and elapsed time without needing a window. Give a second object ownership of the graphics device and reusable resources. A window handler connects the two. It stores pending actions, a clock, the current physical size and whether the window is visible.

| Lifetime | Objects to keep | Replacement trigger |
| --- | --- | --- |
| Match | Teams, rules, score and action history | New match |
| Graphics device | Geometry, paintings, fonts uploaded as textures, pipelines and bind groups | Device loss |
| Surface configuration | Display format, dimensions and output rectangle | Resize or display change |
| Redraw | Acquired image, encoder, transient drawing commands | Present or skip |
| Simulation step | Input transitions and temporary calculations | Advance once |

Keep the original asset bytes accessible after setup. A replacement device needs new graphics objects. Losing the window should leave the score intact.

## Connect a window to a device

A surface represents a destination that the operating system can display. Create the window in the application's resumed callback. Keep shared ownership with Rust's `Arc` so that the surface can retain the window. Use the event loop's display handle for the instance. See `../wgpu/examples/features/src/hello_triangle/mod.rs:122–136`.

```rust
let instance =
    wgpu::Instance::new(wgpu::InstanceDescriptor::new_with_display_handle_from_env(
        Box::new(display_handle),
    ));

let surface = instance.create_surface(window.clone()).unwrap();
let adapter = instance
    .request_adapter(&wgpu::RequestAdapterOptions {
        power_preference: wgpu::PowerPreference::default(),
        // Request an adapter which can render to our surface
        compatible_surface: Some(&surface),
        ..Default::default()
    })
    .await
    .expect("Failed to find an appropriate adapter");
```

Report which adapter was selected. A device capable of drawing a texture might lack a presentation path to this window. An adapter request with the surface checks that requirement early.

After requesting a device and queue, ask the surface for a configuration. See `wgpu-30.0.2/src/api/surface.rs:83–89`.

```rust
pub fn get_default_config(
    &self,
    adapter: &Adapter,
    width: u32,
    height: u32,
) -> Option<SurfaceConfiguration> {
    let caps = self.get_capabilities(adapter);
```

Handle `None` by reporting the incompatible adapter and display. Inspect the chosen format and use it for the final color pipeline. The default configuration starts with these fields in `surface.rs:91–97`.

```rust
usage: wgt::TextureUsages::RENDER_ATTACHMENT,
format: *caps.formats.first()?,
color_space: wgt::SurfaceColorSpace::Auto,
width,
height,
desired_maximum_frame_latency: 2,
present_mode: *caps.present_modes.first()?,
```

Call `surface.configure(&device, &config)` only for nonzero physical dimensions. Release every previous acquired image first. See the conditions in `surface.rs:103–123`. Reconfiguration can wait for graphics work to finish. Combine pending resize events before rebuilding.

```mermaid
stateDiagram-v2
    [*] --> Waiting
    Waiting --> Ready: Resume and configure
    Ready --> Acquired: Success or suboptimal texture
    Ready --> Ready: Timeout skips redraw
    Ready --> Waiting: Occluded until visible
    Waiting --> Ready: Visible with valid configuration
    Ready --> Diagnose: Validation error
    Diagnose --> Ready: Error corrected
    Acquired --> Ready: Submit and present
    Ready --> Waiting: Zero size or suspend
    Ready --> Configure: Outdated or resized
    Acquired --> Configure: Drop first suboptimal image
    Configure --> Ready: Apply valid size
    Ready --> Rebuild: Lost surface
    Rebuild --> Configure: Replacement surface
```

## Preserve the field coordinates

Keep the scene at 1280 by 720 for the first port. The grass shader reads pixel coordinates directly. A larger framebuffer changes their meaning. Add `TextureUsages::TEXTURE_BINDING` to the scene color texture so the presentation pass can sample it. Keep the existing depth attachment at the scene resolution.

Use a final pass with a textured rectangle. If drawing the interface separately, this is the third pass. Clear the whole surface black, then draw inside a centered viewport. For width W and height H use `s = min(W/1280, H/720)`. Subtract the scaled image size from each window dimension and halve the remainder for the offsets.

A 1600 by 1000 window gives scale 1.25 and offsets (0, 50). The field reference point (640, 415) appears at (800, 568.75). Subtract offsets and divide by scale to send a pointer back to the game. Exclude clicks in the black margins. Convert logical window measurements to physical pixels before applying this calculation.

Check a grayscale ramp in the display pass. A surface in the standard red, green and blue color space with an sRGB attachment encodes linear channel values on output. If the reference bytes already represent display values, decode them before that conversion. Otherwise midtones will brighten. Compare the saved scene and presented result separately.

### Draw the final rectangle

Use a separate pipeline for the presentation pass. The following proposed shader takes a sampled scene at binding zero and a linear, clamp-to-edge sampler at binding one. It assumes the sampled values already use the color convention expected by the destination. Adjust that conversion after the grayscale test.

```wgsl
struct ScreenPoint {
    @builtin(position) clip: vec4<f32>,
    @location(0) uv: vec2<f32>,
}
@group(0) @binding(0) var scene: texture_2d<f32>;
@group(0) @binding(1) var filterScene: sampler;

@vertex fn screen(@builtin(vertex_index) i: u32) -> ScreenPoint {
    let uv = vec2<f32>(f32((i << 1u) & 2u), f32(i & 2u));
    let clip = uv * vec2<f32>(2., -2.) + vec2<f32>(-1., 1.);
    return ScreenPoint(vec4<f32>(clip, 0., 1.), uv);
}
@fragment fn display(v: ScreenPoint) -> @location(0) vec4<f32> {
    return textureSample(scene, filterScene, v.uv);
}
```

Run `cargo test --offline --manifest-path design/shader-check/Cargo.toml --test presentation` after fetching the dependencies. The test reads the example above directly, parses the shader and validates both entry points with Naga. A device test still needs the texture, sampler and surface.

The expression `i << 1u` doubles the small vertex number by shifting its bits left once. The operation `& 2u` keeps only the bit worth two. For vertex one this gives (2,0). The shader generates corners without uploading another mesh.

Use triangle-list topology with no vertex buffers, no face culling and no depth attachment. Bind a view of the completed scene. End its previous render pass first. Set the viewport to the scaled rectangle, then call `pass.draw(0..3, 0..1)`. The three generated texture coordinates are (0,0), (2,0) and (0,2). The triangle extends beyond the viewport. Clipping leaves exactly the desired rectangle, with coordinates from zero to one across it. The minus sign in the vertical scale places the first texture row at the top.

Test with four differently colored corners and a one-pixel border. A vertical flip means the texture row direction was reversed twice or missed altogether. Missing edges usually mean the viewport used logical dimensions or the surface configuration is stale. When switching between window sizes, keep sampling the same fixed-size scene view. Rebuild the presentation pipeline if the surface format changes.

## Preserve action order

Capture keyboard transitions in the event handler. The remake filters repeated key events in `Park.luau:35–38`.

```luau
local function key(g:any,e:KeyboardEvent):boolean
    if e.phase~='repeat' then M.key(g,e.key,e.phase=='down') end
    return true
end
```

Store held directions separately from actions that happen once. A press and release can both arrive before the next redraw. Reading the final held state alone loses a quick shot. `Match.luau:273–276` uses a release while charging.

```luau
if k==68 and not down and g.charging then
    M.press(g,1030,660)
    return
end
```

Map the native D key to start and release actions. Map S according to possession, C to switching defenders and Space to a burst. Follow `Match.luau:256–300` for the conditions. Cancel held controls on focus loss. Avoid synthesizing a shot when clearing keys.

Outside the menu, a pointer drag begins strictly between rows 90 and 608. See `Park.luau:13–18`. Movement stays inside the play region in `Park.luau:20–30`.

```luau
local function move(g:any,e:PointerEvent)
    local p=Field.localPoint(g.board.width,g.board.height,e.position)
    if not p then return end
    if g.intro and p.y>=600 and p.y<=684 and math.abs(p.x-640)<310 then
        g.practice=p.x>=640
    end
    if g.drag then
        M.press(g,p.x,math.clamp(p.y,91,607))
        e:hit()
    end
end
```

Associate capture with a pointer identifier for multiple touches. Release on cancellation or exit. Transform the touch with the camera that produced the displayed snapshot. [Camera projection](19-effects.md) explains why using a newer camera during a fast pan can move the target.

## Advance and publish a consistent frame

Take elapsed time from a monotonic clock. Reset the previous time when resuming after suspension. For close comparison, preserve the smaller final step in `Match.luau:413–420`.

```luau
function M.advance(g:any,dt:number)
    while dt>0 do
        local h=math.min(dt,1/60)
        step(g,h)
        if not g.intro then animate(g,h) end
        dt-=h
    end
end
```

For deterministic tests, supply recorded time intervals and ordered actions. A fixed tick with an accumulator changes the sequence when intervals contain remainders. Compare transitions before adopting that alternative. Set a policy for long stalls, such as pausing and discarding suspended time.

Create a reusable uniform buffer with `UNIFORM | COPY_DST`. Fill its 304 bytes in the order described in [the mesh chapter](17-mesh.md). Call the method in `wgpu-30.0.2/src/api/queue.rs:176` once per displayed state.

```rust
pub fn write_buffer(&self, buffer: &Buffer, offset: BufferAddress, data: &[u8]) {
```

Submit after the write. The transfer precedes the submitted commands. Two writes over the same bytes before a single submission can give both draws the last state. Use separate regions with aligned offsets when rendering multiple snapshots together.

```mermaid
sequenceDiagram
    participant E as Event loop
    participant M as Match
    participant G as Graphics queue
    participant W as Window
    participant S as Surface
    E->>M: Consume input and advance
    M-->>E: World snapshot and interface state
    E->>S: Acquire image
    S-->>E: Surface texture
    E->>G: Write uniforms and overlay vertices
    E->>G: Submit scene, overlay and display passes
    E->>W: Notify before presentation
    E->>G: Present surface image
    E->>W: Request next redraw
```

### Wire the stages together in order

Start by replacing the diagnostic capture branch at `design/shader-check/src/main.rs:241–277` in a separate application. Its existing replay path gives you a source of changing frames before the Rust simulation exists. Reject a replay with zero bytes or a length that leaves a remainder after division by 304. The exercise uses integer division, which would silently ignore a partial last record.

The following is pseudocode for the proposed redraw handler. Each phase owns a distinct responsibility. The event loop keeps collecting input between frames.

```text
redraw(now):
    consume ordered actions through now
    advance match using elapsed time since previous update
    deliver new sound events once
    if hidden or size is zero: return
    acquire surface frame or schedule recovery
    choose street or match resources from the same snapshot
    write snapshot bytes and interface vertices
    begin command encoder
    draw scene into fixed color and depth targets
    draw interface into existing color target
    draw presentation triangle into acquired frame
    submit command buffer
    notify window, present frame, request redraw
```

In replay mode replace the first two lines with selection of the record at `floor(elapsedSeconds × 24)`. Bound that index by the recording length. A display at 60 refreshes per second must repeat some records. Advancing one record per redraw would play the sequence 2.5 times too fast. Sound cues and interface state require a separate event stream. The 304 bytes alone contain neither. In live mode take cues from the transition that caused them. A surface retry must never play a second goal sound.

Use this sequence of milestones. First present a single known image and verify margins. Next play a recorded stream at its captured cadence. Then compare Rust snapshots with the Luau fixtures by row before drawing. Finally enable controls, text and audio. At each milestone retain the ability to feed in a known snapshot. If play looks wrong but the recorded stream still works, inspect the simulation and packing before changing the shader.

## Add the score and controls

Draw into the scene texture again using a load operation that preserves its color. Omit depth testing for this overlay. Convert each thick line into two triangles by offsetting its endpoints along a perpendicular unit vector. This creates flat ends. The remake requests round ends at `View.luau:9`. Add semicircles there for closer agreement. A zero-length mark can use a disk if it must stay visible. Emit cards, trails and labels in their original order. Combine adjacent objects that share a pipeline and texture.

Pack rasterized glyphs into a shared texture called an atlas. Store the baseline offset, advance and rectangle of each glyph. The baseline is the row where most letters sit. `View.luau:38–48` centers the measured layout bounds horizontally. Preserve its 16-unit margins and card width limits. See [the fitting example](14-text.md).

```luau
        t.sizing='autoWidth'
        t.origin='baseline'
        t:append(s,{font=if n>=28 and g.title then g.title else g.font,size=n,paint=Paint.with({color=c})})
        local lo,hi=t:bounds()
        local limit=math.min(maxWidth or 1160,2*(math.min(x,1280-x)-16))
        if limit<=0 then return end
        local fit=math.min(1,limit/math.max(1,hi.x-lo.x))
        r:save()
        r:transform(Mat2D.values(fit,0,0,fit,x-fit*(lo.x+hi.x)/2,y-n*.34*(1-fit)))
        t:draw(r)
        r:restore()
```

Multiply foreground color by coverage and opacity once. With premultiplied color, use source factor one and destination factor one minus source alpha. Check thin letters on bright and dark grass for halos. A glyph atlas alone does not shape complex scripts. Add a shaping library if the interface needs them.

## Present and recover

Follow `../wgpu/examples/features/src/framework.rs:195–203` when requesting a drawable image.

```rust
match surface.get_current_texture() {
    CurrentSurfaceTexture::Success(frame) => Some(frame),
    // If we timed out or the window is occluded, skip this frame:
    CurrentSurfaceTexture::Timeout | CurrentSurfaceTexture::Occluded => None,
    // If the surface is outdated or suboptimal, reconfigure and retry.
    CurrentSurfaceTexture::Suboptimal(texture) => {
        drop(texture);
        surface.configure(&context.device, self.config());
```

See `wgpu-30.0.2/src/api/surface_texture.rs:48–79` for all seven outcomes. The sibling example at `framework.rs:195–232` retries once after reconfiguration and accepts a second suboptimal image. If the device itself was lost, rebuild device resources too. Reconfigure an outdated surface. Recreate a lost one. Investigate validation errors before retrying. Bound retries to prevent a busy loop. Once drawing commands have been submitted, follow `framework.rs:546–549`.

```rust
if let Some(window) = &self.window {
    window.pre_present_notify();
}
context.queue.present(frame);
```

Request the next redraw while visible. Remove the screenshot copy, mapping and blocking wait from normal presentation. Test minimizing, resizing during a kick and returning to the game with a key previously held.

## Compare the same work

Run this measurement from the remake root with a compatible device.

```sh
unset STREET STREET_CLIP REPLAY
MATCH_FRAME=design/frames/cut.bin FRAME_COUNT=20 cargo run --release --locked --manifest-path design/shader-check/Cargo.toml
```

`design/shader-check/src/main.rs:219–240` excludes three initial iterations. It times command creation through completion.

```rust
let start = std::time::Instant::now();
let mut commands = d.create_command_encoder(&Default::default());
draw(&mut commands);
q.submit([commands.finish()]);
d.poll(PollType::wait_indefinitely()).unwrap();
```

**Key insight.** This measures synchronized drawing of a fixed state. It excludes simulation, uniform updates, interface rendering, display and image encoding. It includes scheduling and waiting. Twenty samples provide a quick check. Repeat longer runs before drawing performance conclusions.

Compare identical frame bytes, geometry, resolution, adapter, backend and build settings. Check pixel differences before speed. Then measure an interactive run separately. Track input, simulation, upload, command recording, graphics execution and presentation delays. Report the median and 95th percentile with sample count. At 60 frames per second the total frame interval is 16.67 milliseconds. Overlapping work means isolated durations need careful interpretation.

[Measurement](26-measure.md) distinguishes comparable results from open questions. Continue with [simulation](21-simulation.md) to implement the rules that generate each new snapshot.
