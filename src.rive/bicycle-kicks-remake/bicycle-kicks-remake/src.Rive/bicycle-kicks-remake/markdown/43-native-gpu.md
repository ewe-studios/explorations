# How 304 bytes move eight players and their shadows

Rust sends a description of the current pose to graphics memory. The GPU combines it with reusable shapes to produce thousands of transformed points. The match rules run once per tick regardless of how many triangles cover a shoe.

## From a window to a drawing surface

`native/src/render.rs` lines 84–99

```rust
pub fn new(window: Arc<Window>) -> Self {
    let size = window.inner_size();
    let instance = Instance::new(InstanceDescriptor::new_without_display_handle());
    let surface = instance.create_surface(window).unwrap();
    let a = pollster::block_on(instance.request_adapter(&RequestAdapterOptions {
        compatible_surface: Some(&surface),
        ..Default::default()
    }))
    .expect("No graphics adapter for the window");
    eprintln!("Graphics: {} {:?}", a.get_info().name, a.get_info().backend);
    let (d, q) = pollster::block_on(a.request_device(&Default::default())).unwrap();
    let mut cfg = surface
        .get_default_config(&a, size.width.max(1), size.height.max(1))
        .unwrap();
    cfg.present_mode = PresentMode::Fifo;
    surface.configure(&d, &cfg);
```

The surface represents the window's supply of displayable images. An adapter represents a graphics implementation that can display there. A device creates resources. A queue orders writes and recorded work. FIFO means first in, first out. Presentation respects queue order and can make the producer wait when images are busy.

```mermaid
flowchart TD
  A[Field Luau] --> B[Rive GPU pass]
  B --> C[ORE Metal implementation]
  D[Rust renderer] --> E[wgpu validation and command recording]
  E --> F[Metal backend]
  C --> G[Apple M5]
  F --> G
  G --> H[Color image]
```

Both paths target Metal on the measured Mac. They have different host implementations. Rust calls wgpu, whose shader tooling uses Naga to process WGSL, the WebGPU shading language. Metal runs the resulting native shaders. [The paired experiment](45-native-cost.md) checks the stage boundaries. Matching source alone cannot establish identical instructions or scheduling.

`native/src/render.rs` lines 100–117

```rust
let fmt = TextureFormat::Rgba8Unorm;
let target = d.create_texture(&texture(
    1280,
    720,
    fmt,
    TextureUsages::RENDER_ATTACHMENT
        | TextureUsages::COPY_SRC
        | TextureUsages::TEXTURE_BINDING,
));
let color = target.create_view(&Default::default());
let depth = d
    .create_texture(&texture(
        1280,
        720,
        TextureFormat::Depth32Float,
        TextureUsages::RENDER_ATTACHMENT,
    ))
    .create_view(&Default::default());
```

One color pixel uses four bytes, one per channel. Depth stores a single four-byte floating-point number describing closeness. At 1280 by 720 each image has 921,600 entries or 3,686,400 logical bytes. Actual allocations can include alignment and metadata. Color can be sampled or copied later. Depth is temporary.

## Decide what belongs at startup

`native/src/render.rs` lines 118–157

```rust
let buf = |contents: &[u8], usage| {
    d.create_buffer_init(&BufferInitDescriptor {
        label: None,
        contents,
        usage,
    })
};
let params = buf(&[0; 304], BufferUsages::UNIFORM | BufferUsages::COPY_DST);
let upload = |w, h, fmt, bytes: &[u8]| {
    d.create_texture_with_data(
        &q,
        &texture(w, h, fmt, TextureUsages::TEXTURE_BINDING),
        TextureDataOrder::LayerMajor,
        bytes,
    )
    .create_view(&Default::default())
};
let photo = |bytes: &[u8]| {
    let img = image::load_from_memory(bytes).unwrap().into_rgba8();
    upload(img.width(), img.height(), fmt, &img)
};
let day = photo(include_bytes!("../../assets/Park.jpg"));
let night = photo(include_bytes!("../../assets/Floodlit.jpg"));
let sampler = d.create_sampler(&SamplerDescriptor {
    min_filter: FilterMode::Linear,
    mag_filter: FilterMode::Linear,
    ..Default::default()
});
let mesh = |vertices: &[u8], indices: &[u8], instances| Mesh {
    verts: buf(vertices, BufferUsages::VERTEX),
    indices: buf(indices, BufferUsages::INDEX),
    count: (indices.len() / 2) as u32,
    instances,
};
let shader = |s: &'static str| {
    d.create_shader_module(ShaderModuleDescriptor {
        label: None,
        source: ShaderSource::Wgsl(s.into()),
    })
};
```

Follow a JPEG through the native path. The executable contains compressed bytes. The decoder expands them into red, green, blue and opacity channels. The upload creates an image and a view. A view describes the part of a texture a shader can read. Both paintings stay available across the transition. Changing night lighting takes one changing number instead of repeatedly decoding intermediate pictures.

The pose buffer has two usage flags. Uniform lets many shader invocations consult the same small block. Copy destination permits the queue to replace its contents. A static vertex buffer only needs its vertex role after initialization. These roles let the implementation validate how each resource will be used.

## Two kinds of data

`native/src/render.rs` lines 219–243

```rust
let kids = include_bytes!("../../assets/Kids.bin");
let scenes = [
    scene(
        include_str!("../../Stadium.wgsl"),
        [
            mesh(
                include_bytes!("../../assets/Ground.bin"),
                include_bytes!("../../assets/Objects.bin"),
                1,
            ),
            mesh(kids, include_bytes!("../../assets/Faces.bin"), 16),
        ],
    ),
    scene(
        include_str!("../../Avenue.wgsl"),
        [
            mesh(
                include_bytes!("../../assets/Street.bin"),
                include_bytes!("../../assets/Blocks.bin"),
                1,
            ),
            mesh(kids, include_bytes!("../../assets/Walk.bin"), 6),
        ],
    ),
];
```

The static mesh has a vertex buffer containing points and an index buffer listing which points form triangles. A 16-bit index occupies two bytes. Adjacent triangles can reuse a corner. The stadium and avenue each bind one environment and one character mesh. The character vertex file is shared on disk. Each construction still allocates a GPU vertex buffer.

`native/src/render.rs` lines 158–190

```rust
let scene = |source, meshes| {
    let module = shader(source);
    let pipe = d.create_render_pipeline(&RenderPipelineDescriptor {
        label: None,
        layout: None,
        vertex: VertexState {
            module: &module,
            entry_point: Some("vs"),
            compilation_options: Default::default(),
            buffers: &[Some(VertexBufferLayout {
                array_stride: 48,
                step_mode: VertexStepMode::Vertex,
                attributes: &vertex_attr_array![0=>Float32x4,1=>Float32x4,2=>Float32x4],
            })],
        },
        fragment: Some(FragmentState {
            module: &module,
            entry_point: Some("fs"),
            compilation_options: Default::default(),
            targets: &[Some(fmt.into())],
        }),
        primitive: Default::default(),
        depth_stencil: Some(DepthStencilState {
            format: TextureFormat::Depth32Float,
            depth_write_enabled: Some(true),
            depth_compare: Some(CompareFunction::LessEqual),
            stencil: Default::default(),
            bias: Default::default(),
        }),
        multisample: Default::default(),
        multiview_mask: None,
        cache: None,
    });
```

Three groups of four floats give a stride of 48 bytes. Stride tells hardware how far to jump to find the next vertex. Within one vertex the three groups start at bytes 0, 16 and 32. An incorrect stride can leave the first point intact while scrambling everything after it.

Depth starts at one. A fragment at 0.4 passes the less-than-or-equal comparison and stores 0.4. A later fragment at 0.7 fails there. A fragment at 0.2 can replace it. This gives crossing players correct visibility without sorting all triangles on the CPU.

`native/src/render.rs` lines 191–212

```rust
let group = d.create_bind_group(&BindGroupDescriptor {
    label: None,
    layout: &pipe.get_bind_group_layout(0),
    entries: &[
        BindGroupEntry {
            binding: 0,
            resource: params.as_entire_binding(),
        },
        BindGroupEntry {
            binding: 1,
            resource: BindingResource::TextureView(&day),
        },
        BindGroupEntry {
            binding: 2,
            resource: BindingResource::TextureView(&night),
        },
        BindGroupEntry {
            binding: 3,
            resource: BindingResource::Sampler(&sampler),
        },
    ],
});
```

Compare these binding numbers against [Field.draw](41-native-port.md). Rust constructs a group for each pipeline using the layout inferred from its shader. Selecting a scene retrieves its matching group. No new group is needed on a return to the menu.

## Translate the byte layout

`Field.luau` lines 51–65

```luau
function F.pack(g:any,data:buffer)
    local function row(i:number,x:number,y:number,z:number,w:number)
        buffer.writef32(data,i*16,x)
        buffer.writef32(data,i*16+4,y)
        buffer.writef32(data,i*16+8,z)
        buffer.writef32(data,i*16+12,w)
    end
    if g.intro then
        row(0,10-1.6*g.clock,0,0,g.dark)
        row(2,g.clock,0,0,0)
        return
    end
    row(0,g.cam,g.depth,g.zoom,g.dark)
    row(1,g.x,g.h,g.z,g.flash)
    row(2,g.clock,g.active-1,g.goal,g.wind)
```

Luau writes the components separately. For row two the addresses are 32, 36, 40 and 44. The active player occupies byte offset 36. Luau player four becomes shader index three. Rust already counts from zero. Subtracting one again in Rust would mark the wrong player while leaving every buffer validation check green.

`native/src/game.rs` lines 789–821

```rust
pub fn frame(&self) -> [[f32; 4]; 19] {
    let mut rows = [[0.; 4]; 19];
    if self.menu {
        rows[0] = [10. - 1.6 * self.clock, 0., 0., self.dark];
        rows[2][0] = self.clock;
        return rows;
    }
    rows[0] = [self.cam.x, self.cam.y, self.zoom, self.dark];
    rows[1] = [self.ball.x, self.height, self.ball.y, self.flash];
    rows[2] = [self.clock, self.active as f32, self.goal, self.wind];
    for (i, p) in self.players.iter().enumerate() {
        let flip = if self.wind > 0. && self.owner == Some(i) {
            1. - self.wind / 0.7
        } else if p.recover > 0. {
            2. - p.recover / 0.56
        } else {
            0.
        };
        let cheer = if i == self.last && self.goal > 0. {
            ((2.5 - self.goal) * PI / 2.5).sin()
        } else {
            0.
        };
        rows[i + 3] = [p.pos.x, p.pos.y, p.face, p.run];
        rows[i + 11] = [
            flip,
            cheer,
            p.stride,
            ((1. - p.shot / 0.34) * PI).sin().max(0.),
        ];
    }
    rows
}
```

`Stadium.wgsl` lines 1–12

```wgsl
// Each instance uses two rows. The second set of eight instances casts shadows.
struct MatchFrame {
    camera: vec4<f32>,
    ball: vec4<f32>,
    play: vec4<f32>,
    player: array<vec4<f32>,8>,
    motion: array<vec4<f32>,8>,
}
@group(0) @binding(0) var<uniform> frame: MatchFrame;
@group(0) @binding(1) var daylight: texture_2d<f32>;
@group(0) @binding(2) var floodlit: texture_2d<f32>;
@group(0) @binding(3) var linearSampler: sampler;
```

| Rows from zero | Byte starts | Meaning |
|---|---|---|
| 0 | 0 | Camera across, depth, zoom, darkness |
| 1 | 16 | Ball across, height, depth, flash |
| 2 | 32 | Clock, active index, goal countdown, windup |
| 3 through 10 | 48 through 160 | Position on field, facing angle, run phase |
| 11 through 18 | 176 through 288 | Flip, cheer, stride, shot |

Four 32-bit floats occupy sixteen bytes. Nineteen rows occupy 304 bytes. For player three, read row six at byte 96 and row fourteen at byte 224. The final component of the final row starts at byte 300. An index here counts from zero.

`Avenue.wgsl` lines 1–10

```wgsl
struct Scene {
    camera: vec4<f32>,
    ball: vec4<f32>,
    play: vec4<f32>,
    poses: array<vec4<f32>,16>,
}
@group(0) @binding(0) var<uniform> frame: Scene;
@group(0) @binding(1) var day: texture_2d<f32>;
@group(0) @binding(2) var night: texture_2d<f32>;
@group(0) @binding(3) var linearSampler: sampler;
```

The street accepts the same byte count. Its camera row carries a moving horizontal coordinate. The menu branch returns early with most rows zero. Choosing a compatible layout saves buffer changes. It does not make the two cameras interchangeable.

## Follow one elbow

```mermaid
flowchart LR
  I[Instance number] --> P[Player and motion rows]
  V[Vertex and joint IDs] --> A[Joint A]
  V --> B[Joint B]
  P --> A
  P --> B
  A --> M[Weighted position and normal]
  B --> M
  M --> S{Shadow copy?}
  S -->|yes| F[Flatten onto turf]
  S -->|no| W[Keep height]
  F --> C[Project]
  W --> C
```

`Stadium.wgsl` lines 95–128

```wgsl
@vertex fn vs(@location(0) pos:vec4<f32>,@location(1) norm:vec4<f32>,@location(2) info:vec4<f32>,@builtin(instance_index) instance:u32)->Vertex {
    let tag=u32(norm.w);
    let id=instance%8u;
    var p=pos.xyz;
    var n=norm.xyz;
    var out:Vertex;
    out.local=p;
    out.item=vec2(tag,id);
    if(tag==100u){
        out.clip=vec4(p.xy,.9999,1.);
        out.normal=n;
        return out;
    }
    if(tag<100u){
        let player=frame.player[id];
        let motion=frame.motion[id];
        let hair=tag==7u || tag==18u || tag>=21u;
        let style=array<u32,8>(18u,21u,49u,23u,24u,25u,29u,50u);
        let useHair=tag==style[id] || (id==6u && (tag==30u || tag==31u)) || (id==7u && tag==51u) || (id==4u && tag==26u);
        if(hair && !useHair){
            out.clip=vec4(2.,2.,2.,1.);
            out.normal=n;
            return out;
        }
        let a=u32(pos.w);
        let b=u32(info.y);
        p=mix(articulate(p,a,player,motion,1.),articulate(p,b,player,motion,1.),info.x);
        n=mix(articulate(n,a,player,motion,0.),articulate(n,b,player,motion,0.),info.x);
        p=p*.87+vec3(player.x,0.,player.y);
        if(instance>=8u){
            out.local=p-vec3(player.x,0.,player.y);
            p=vec3(p.x+p.y*.82,.008,p.z+p.y*.31);
            out.item.x=105u;
        }
```

Instance eleven has remainder three when divided by eight. It reads the same player as instance three. A style check sends unused hair outside the visible volume. Those vertices still enter the shader. The check saves subsequent visible work.

The two joint identifiers select different transformations. A weight of 0.25 keeps three quarters of the first result and a quarter of the second. Transforming a point includes translation. A normal is the direction facing out of the surface. Translating that direction would change the lighting when a player simply walked sideways. The final argument distinguishes these two cases.

For the shadow copy, a point two units high moves 1.64 across and 0.62 in depth. Its new height is 0.008. The small offset keeps the shadow above the turf. This trick assumes a flat receiver. It cannot wrap a shadow over a staircase.

`Stadium.wgsl` lines 221–225

```wgsl
let shade=.62+.28*smoothstep(-.07,.04,lit)+.22*smoothstep(.48,.6,lit);
    let rim=pow(1.-abs(n.z),3.)*max(0.,lit);
    let color=base*shade*mix(vec3(1.,.995,.94),vec3(.68,.76,1.),dark)+rim*vec3(.42,.31,.14);
    return vec4(color,1.);
}
```

The two smooth thresholds produce bands of light. A surface below both bands gets a multiplier of 0.62. Above both it reaches 1.12 before tint and rim. The rim term grows as the normal turns sideways. Cubing a half leaves one eighth, concentrating the highlight near the edge.

**Key insight.** Instancing shrinks the list of instructions the CPU records. Each additional body or shadow still asks the GPU to transform vertices. Follow the [final composite](44-native-hud.md) and [measure both costs](46-native-lab.md).
