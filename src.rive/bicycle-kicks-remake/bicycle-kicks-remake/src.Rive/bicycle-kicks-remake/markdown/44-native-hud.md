# Fit the field, draw the score and play the goal

The native renderer builds a 1280 by 720 picture in two passes. A third pass fits that picture into the window. The pointer follows the same route backwards.

![The goal frame including the score and effects](../media/native-goal.png)

## What survives a pass?

A render pass groups drawing instructions that share destinations. An attachment is an image used as one of those destinations. At the beginning we choose whether to clear or preserve the old contents. At the end we decide what later work will need.

```mermaid
flowchart LR
  A[Acquire window image] --> B[Clear scene and depth]
  B --> C[Draw world and players]
  C --> D[Discard depth]
  C --> E[Load scene color]
  E --> F[Blend HUD]
  F --> G[Sample into fitted viewport]
  G --> H[Present]
  F --> I[Optional capture]
```

`native/src/render.rs` lines 348–386

```rust
let screen = frame.texture.create_view(&Default::default());
let d = &self.device;
let q = &self.queue;
let mut encoder = d.create_command_encoder(&Default::default());
let scene = &self.scenes[usize::from(g.menu)];
q.write_buffer(&self.params, 0, bytemuck::cast_slice(&g.frame()));
self.hud.build(g, pad);
q.write_buffer(&self.vertices, 0, bytemuck::cast_slice(&self.hud.vertices));
{
    let mut p = encoder.begin_render_pass(&RenderPassDescriptor {
        color_attachments: &[attachment(&self.color, LoadOp::Clear(Color::BLACK))],
        depth_stencil_attachment: Some(RenderPassDepthStencilAttachment {
            view: &self.depth,
            depth_ops: Some(Operations {
                load: LoadOp::Clear(1.),
                store: StoreOp::Discard,
            }),
            stencil_ops: None,
        }),
        ..Default::default()
    });
    p.set_pipeline(&scene.pipe);
    p.set_bind_group(0, &scene.group, &[]);
    for mesh in &scene.meshes {
        p.set_vertex_buffer(0, mesh.verts.slice(..));
        p.set_index_buffer(mesh.indices.slice(..), IndexFormat::Uint16);
        p.draw_indexed(0..mesh.count, 0, 0..mesh.instances);
    }
}
{
    let mut p = encoder.begin_render_pass(&RenderPassDescriptor {
        color_attachments: &[attachment(&self.color, LoadOp::Load)],
        ..Default::default()
    });
    p.set_pipeline(&self.ink);
    p.set_bind_group(0, &self.atlas, &[]);
    p.set_vertex_buffer(0, self.vertices.slice(..));
    p.draw(0..self.hud.vertices.len() as u32, 0..1);
}
```

The first loop issues two indexed draws. The heads-up display, or HUD, uses one more draw. It loads the existing color without attaching the field's depth image. Otherwise a nearby head might hide the score. Clearing the color again would erase the entire field.

## Turn letters into triangles

`native/src/hud.rs` lines 12–23

```rust
const SIZE: usize = 1024;
const PX: f32 = 84.;

#[derive(Clone, Copy, bytemuck::Pod, bytemuck::Zeroable)]
#[repr(C)]
pub struct Vertex {
    xy: [f32; 2],
    uv: [f32; 2],
    color: [u8; 4],
}
#[derive(Clone, Copy)]
struct Glyph {
```

`native/src/hud.rs` lines 34–52

```rust
pub fn new() -> (Self, Vec<u8>) {
    let font = fontdue::Font::from_bytes(
        include_bytes!("../../assets/Bangers.ttf") as &[u8],
        Default::default(),
    )
    .unwrap();
    let mut atlas = vec![0; SIZE * SIZE];
    for y in 0..6 {
        atlas[y * SIZE..y * SIZE + 6].fill(255);
    }
    let mut glyphs = HashMap::new();
    let (mut x, mut y, mut row) = (10, 2, 0);
    for ch in ' '..='~' {
        let (m, data) = font.rasterize(ch, PX);
        if x + m.width + 2 > SIZE {
            x = 2;
            y += row + 5;
            row = 0;
        }
```

Rive can render paths and text through its drawing system. The native game has a small known vocabulary. It rasterizes printable ASCII characters at 84 pixels into one 1024 square atlas. An atlas packs many little pictures into a single texture. Each pixel stores one coverage byte. The base image takes 1,048,576 bytes.

`native/src/hud.rs` lines 77–89

```rust
fn quad(&mut self, points: [V; 4], uv: V, span: V, c: u32) {
    let coords = [uv, uv + v(span.x, 0.), uv + span, uv + v(0., span.y)];
    for i in [0, 1, 2, 0, 2, 3] {
        self.vertices.push(Vertex {
            xy: points[i].to_array(),
            uv: (coords[i] / SIZE as f32).to_array(),
            color: c.to_be_bytes(),
        });
    }
}
fn solid(&mut self, points: [V; 4], color: u32) {
    self.quad(points, V::splat(3.), V::ZERO, color);
}
```

Trace corners zero, one, two and then zero, two, three. The triangles share a diagonal and cover a rectangle. UV coordinates tell the shader where to look on the atlas. Dividing by 1024 turns a pixel position into a fraction of the image.

Why fill a six-by-six white square during initialization? Every corner of a solid panel points to the same spot inside that square. The sampler returns full coverage even between pixels. A panel can therefore sit between two letters in the same draw without changing textures.

`native/src/overlay.wgsl` lines 1–13

```wgsl
struct Vertex {
    @builtin(position) pos:vec4f,
    @location(0) uv:vec2f,
    @location(1) color:vec4f,
}
@group(0) @binding(0) var picture:texture_2d<f32>;
@group(0) @binding(1) var filtering:sampler;
@vertex fn hud(@location(0) xy:vec2f,@location(1) uv:vec2f,@location(2) color:vec4f)->Vertex{
    return Vertex(vec4f(xy/vec2f(640.,-360.)+vec2f(-1.,1.),0.,1.),uv,color);
}
@fragment fn ink(in:Vertex)->@location(0) vec4f {
    return vec4f(in.color.rgb,in.color.a*textureSample(picture,filtering,in.uv).r);
}
```

The vertex shader maps the center (640, 360) to (0, 0). The negative divisor flips vertical direction. The fragment shader multiplies the requested opacity by sampled coverage. A half-covered edge with opacity 0.8 contributes 0.4 alpha. Blending lets some turf show through.

Each vertex contains two coordinates, two texture coordinates and four color bytes. Four floats plus four bytes total twenty bytes. A six-vertex letter costs 120 bytes in the upload. Larger fonts reveal the limits of this fixed atlas. A multilingual interface would also need character coverage and shaping beyond these ASCII lookups.

## Resize without cropping

`native/src/render.rs` lines 11–21

```rust
pub const LOGICAL: Vec2 = Vec2::new(1280., 720.);
pub fn fit(w: u32, h: u32) -> (Vec2, f32) {
    let size = vec2(w as f32, h as f32);
    let scale = (size / LOGICAL).min_element();
    ((size - LOGICAL * scale) * 0.5, scale)
}
pub fn local(w: u32, h: u32, p: Vec2) -> Option<Vec2> {
    let (offset, scale) = fit(w, h);
    let q = (p - offset) / scale;
    (scale > 0. && q.cmpge(Vec2::ZERO).all() && q.cmple(LOGICAL).all()).then_some(q)
}
```

Divide the physical width by 1280 and height by 720. The smaller answer fits both dimensions. For 1540 by 1200 the scale is 1.203125. The picture occupies 1540 by 866.25 pixels. The unused 333.75 pixels split evenly above and below.

```mermaid
flowchart TD
  A[Physical pointer] --> B[Subtract centered offset]
  B --> C[Divide by fit scale]
  C --> D{Inside logical rectangle?}
  D -->|no| E[Ignore margin]
  D -->|yes| F[Check buttons]
  F -->|Field destination| G[Undo camera projection]
  G --> H[Clamp to pitch]
```

At (770, 600), subtract 166.875 from the vertical coordinate and divide both components by 1.203125. You get (640, 360). A tap at (770, 100) lands above the picture. Reject it before checking a button.

`native/src/game.rs` lines 458–470

```rust
pub fn project(&self, pos: V, h: f32) -> V {
    let d = pos - self.cam;
    v(640., 415.) + v(d.x * 60., d.y * 19. - h * 60.) * (self.zoom / (1. - d.y / 38.))
}
pub fn target(&mut self, p: V) {
    let y = (p.y - 415.) / self.zoom;
    let z = y / (19. + y / 38.).max(1.);
    self.dest = Some(
        (self.cam + v((p.x - 640.) * (1. - z / 38.) / (60. * self.zoom), z))
            .clamp(-LIMIT, LIMIT),
    );
    self.playing = true;
}
```

The second inverse assumes a point on the grass. Let z be depth relative to the camera. After removing zoom and the vertical origin, the screen displacement y equals 19 times z divided by (1 minus z divided by 38). Multiply through and collect the z terms. The result is z times (19 plus y divided by 38) equals y. That explains the divisor in `target`. A flying ball has height, so this inverse finds the ground along the viewing direction.

`native/src/render.rs` lines 387–412

```rust
{
    let mut p = encoder.begin_render_pass(&RenderPassDescriptor {
        color_attachments: &[attachment(
            &screen,
            LoadOp::Clear(Color {
                r: 0.035,
                g: 0.05,
                b: 0.09,
                a: 1.,
            }),
        )],
        ..Default::default()
    });
    let (offset, s) = fit(self.cfg.width, self.cfg.height);
    p.set_viewport(
        offset.x.max(0.),
        offset.y.max(0.),
        1280. * s,
        720. * s,
        0.,
        1.,
    );
    p.set_pipeline(&self.present);
    p.set_bind_group(0, &self.image, &[]);
    p.draw(0..3, 0..1);
}
```

`native/src/overlay.wgsl` lines 14–24

```wgsl
@vertex fn screen(@builtin(vertex_index) i:u32)->Vertex {
    let uv=vec2f(f32((i<<1u)&2u),f32(i&2u));
    return Vertex(vec4f(uv*vec2f(2.,-2.)+vec2f(-1.,1.),0.,1.),uv,vec4f(1.));
}
@fragment fn show(in:Vertex)->@location(0) vec4f {
    return textureSample(picture,filtering,in.uv);
}
@fragment fn srgb(in:Vertex)->@location(0) vec4f {
    let c=textureSample(picture,filtering,in.uv).rgb;
    return vec4f(select(pow((c+0.055)/1.055,vec3f(2.4)),c/12.92,c<=vec3f(0.04045)),1.);
}
```

The last draw uses three vertices. The generated UV corners are (0, 0), (2, 0) and (0, 2). The visible square fits inside that oversized triangle. The viewport controls where it lands. The sRGB variant decodes stored display values before automatic surface encoding. Applying another encoding directly would brighten the picture.

`native/src/render.rs` lines 327–347

```rust
pub fn resize(&mut self, w: u32, h: u32) {
    if w > 0 && h > 0 {
        self.cfg.width = w;
        self.cfg.height = h;
        self.surface.configure(&self.device, &self.cfg);
    }
}
pub fn draw(&mut self, g: &Game, pad: bool, window: &Arc<Window>, snapshot: Option<&str>) {
    let frame = match self.surface.get_current_texture() {
        CurrentSurfaceTexture::Success(f) | CurrentSurfaceTexture::Suboptimal(f) => f,
        CurrentSurfaceTexture::Timeout | CurrentSurfaceTexture::Occluded => return,
        CurrentSurfaceTexture::Validation => panic!("Surface validation failed"),
        reason => {
            if matches!(reason, CurrentSurfaceTexture::Lost) {
                self.surface = self.instance.create_surface(window.clone()).unwrap();
            }
            let size = window.inner_size();
            self.resize(size.width, size.height);
            return;
        }
    };
```

A timeout skips a picture. A lost surface needs a fresh connection to the window. Reconfiguration ignores zero sizes. The validation error path stops the program. These paths have different consequences for a minimized window and a programming error.

## Hear an event once

`native/src/audio.rs` lines 10–21

```rust
bank!(
        "street", "street2", "street3", "grass", "grass2", "grass3", "parkAir", "trap", "kick",
        "perfect", "steal", "save", "goal", "dash", "bounce", "net"
    )
    .into_iter()
    .map(|(name, bytes)| {
        let source = Decoder::new(Cursor::new(bytes)).unwrap().buffered();
        assert!(source.clone().count() > 0);
        (name, source)
    })
    .collect()
}
```

`native/src/audio.rs` lines 42–56

```rust
pub fn update(&mut self, muted: bool, events: &[(&str, f32)]) {
        if muted {
            self.voices.clear();
            return;
        }
        self.voices.retain(|s| !s.empty());
        for &(name, gain) in events {
            if let Ok(voice) = Sink::try_new(&self.out) {
                voice.set_volume(gain);
                voice.append(self.clips[name].clone());
                self.voices.push(voice);
            }
        }
    }
}
```

Startup traverses a buffered clone to prepare the samples. Each event gets its own playback sink, a handle to a sound in progress. A goal can start the net and crowd simultaneously. Dropping finished sinks keeps the active list small. Muting clears it. No output device leaves the game playable through the optional audio path.

**Key insight.** The scoreboard represents a continuing condition. The goal sound represents a transition. Reading the score every redraw is correct. Replaying the sound every redraw would create a crowd of overlapping clips. See [the event loop](41-native-port.md) and [the byte counts](46-native-lab.md).
