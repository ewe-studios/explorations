use crate::{
    game::Game,
    hud::{Hud, Vertex},
};
use glam::{Vec2, vec2};
use std::sync::Arc;
use wgpu::util::{BufferInitDescriptor, DeviceExt, TextureDataOrder};
use wgpu::*;
use winit::window::Window;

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
struct Mesh {
    verts: Buffer,
    indices: Buffer,
    count: u32,
    instances: u32,
}
struct Scene {
    pipe: RenderPipeline,
    group: BindGroup,
    meshes: [Mesh; 2],
}
pub struct Renderer {
    instance: Instance,
    surface: Surface<'static>,
    cfg: SurfaceConfiguration,
    device: Device,
    queue: Queue,
    target: Texture,
    color: TextureView,
    depth: TextureView,
    scenes: [Scene; 2],
    params: Buffer,
    hud: Hud,
    vertices: Buffer,
    ink: RenderPipeline,
    atlas: BindGroup,
    present: RenderPipeline,
    image: BindGroup,
}
fn texture(
    w: u32,
    h: u32,
    format: TextureFormat,
    usage: TextureUsages,
) -> TextureDescriptor<'static> {
    TextureDescriptor {
        label: None,
        size: Extent3d {
            width: w,
            height: h,
            depth_or_array_layers: 1,
        },
        mip_level_count: 1,
        sample_count: 1,
        dimension: TextureDimension::D2,
        format,
        usage,
        view_formats: &[],
    }
}
fn attachment(view: &TextureView, load: LoadOp<Color>) -> Option<RenderPassColorAttachment<'_>> {
    Some(RenderPassColorAttachment {
        view,
        resolve_target: None,
        depth_slice: None,
        ops: Operations {
            load,
            store: StoreOp::Store,
        },
    })
}
impl Renderer {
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
            Scene {
                pipe,
                group,
                meshes,
            }
        };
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
        let (hud, pixels) = Hud::new();
        let glyphs = upload(1024, 1024, TextureFormat::R8Unorm, &pixels);
        let vertices = d.create_buffer(&BufferDescriptor {
            label: None,
            size: 4096 * size_of::<Vertex>() as u64,
            usage: BufferUsages::VERTEX | BufferUsages::COPY_DST,
            mapped_at_creation: false,
        });
        let module = shader(include_str!("overlay.wgsl"));
        let flat = |ui: bool, view: &TextureView| {
            let layouts = [Some(VertexBufferLayout {
                array_stride: size_of::<Vertex>() as u64,
                step_mode: VertexStepMode::Vertex,
                attributes: &vertex_attr_array![0=>Float32x2,1=>Float32x2,2=>Unorm8x4],
            })];
            let pipe = d.create_render_pipeline(&RenderPipelineDescriptor {
                label: None,
                layout: None,
                vertex: VertexState {
                    module: &module,
                    entry_point: Some(if ui { "hud" } else { "screen" }),
                    compilation_options: Default::default(),
                    buffers: if ui { &layouts } else { &[] },
                },
                fragment: Some(FragmentState {
                    module: &module,
                    entry_point: Some(if ui {
                        "ink"
                    } else if cfg.format.is_srgb() {
                        "srgb"
                    } else {
                        "show"
                    }),
                    compilation_options: Default::default(),
                    targets: &[Some(ColorTargetState {
                        format: if ui { fmt } else { cfg.format },
                        blend: ui.then_some(BlendState::ALPHA_BLENDING),
                        write_mask: ColorWrites::ALL,
                    })],
                }),
                primitive: Default::default(),
                depth_stencil: None,
                multisample: Default::default(),
                multiview_mask: None,
                cache: None,
            });
            let group = d.create_bind_group(&BindGroupDescriptor {
                label: None,
                layout: &pipe.get_bind_group_layout(0),
                entries: &[
                    BindGroupEntry {
                        binding: 0,
                        resource: BindingResource::TextureView(view),
                    },
                    BindGroupEntry {
                        binding: 1,
                        resource: BindingResource::Sampler(&sampler),
                    },
                ],
            });
            (pipe, group)
        };
        let (ink, atlas) = flat(true, &glyphs);
        let (present, image) = flat(false, &color);
        Self {
            instance,
            surface,
            cfg,
            device: d,
            queue: q,
            target,
            color,
            depth,
            scenes,
            params,
            hud,
            vertices,
            ink,
            atlas,
            present,
            image,
        }
    }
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
        let capture = snapshot.map(|path| {
            let out = d.create_buffer(&BufferDescriptor {
                label: None,
                size: 1280 * 720 * 4,
                usage: BufferUsages::COPY_DST | BufferUsages::MAP_READ,
                mapped_at_creation: false,
            });
            encoder.copy_texture_to_buffer(
                self.target.as_image_copy(),
                TexelCopyBufferInfo {
                    buffer: &out,
                    layout: TexelCopyBufferLayout {
                        offset: 0,
                        bytes_per_row: Some(5120),
                        rows_per_image: Some(720),
                    },
                },
                self.target.size(),
            );
            (path, out)
        });
        q.submit([encoder.finish()]);
        window.pre_present_notify();
        q.present(frame);
        if let Some((path, out)) = capture {
            out.slice(..).map_async(MapMode::Read, |r| r.unwrap());
            d.poll(PollType::wait_indefinitely()).unwrap();
            let file = if path == "sunbreak.png" {
                let home = std::env::var_os("HOME")
                    .map(std::path::PathBuf::from)
                    .unwrap_or_else(std::env::temp_dir);
                let now = std::time::SystemTime::now()
                    .duration_since(std::time::UNIX_EPOCH)
                    .unwrap_or_default();
                home.join("Pictures")
                    .join(format!("Sunbreak-{}.png", now.as_millis()))
            } else {
                std::path::PathBuf::from(path)
            };
            if let Err(err) = image::save_buffer(
                &file,
                &out.slice(..).get_mapped_range().unwrap(),
                1280,
                720,
                image::ColorType::Rgba8,
            ) {
                if path != "sunbreak.png" {
                    panic!("Capture failed: {err}");
                }
                eprintln!("Cannot write {}: {err}", file.display());
            }
        }
    }
}
