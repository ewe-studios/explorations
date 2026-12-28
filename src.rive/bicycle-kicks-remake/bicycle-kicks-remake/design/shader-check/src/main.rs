use wgpu::util::{BufferInitDescriptor, DeviceExt, TextureDataOrder};
use wgpu::*;
fn main() {
    let inst = Instance::new(InstanceDescriptor::new_without_display_handle());
    let a = pollster::block_on(inst.request_adapter(&Default::default())).unwrap();
    println!("{:?}", a.get_info());
    let (d, q) = pollster::block_on(a.request_device(&Default::default())).unwrap();
    let street = std::env::var_os("STREET").is_some();
    let source = if street { "Avenue.wgsl" } else { "Stadium.wgsl" };
    let shader = d.create_shader_module(ShaderModuleDescriptor {
        label: None,
        source: ShaderSource::Wgsl(std::fs::read_to_string(source).unwrap().into()),
    });
    let fmt = TextureFormat::Rgba8Unorm;
    let depth = TextureFormat::Depth32Float;
    let pipe = d.create_render_pipeline(&RenderPipelineDescriptor {
        label: None,
        layout: None,
        vertex: VertexState {
            module: &shader,
            entry_point: Some("vs"),
            compilation_options: Default::default(),
            buffers: &[Some(VertexBufferLayout {
                array_stride: 48,
                step_mode: VertexStepMode::Vertex,
                attributes: &vertex_attr_array![0=>Float32x4,1=>Float32x4,2=>Float32x4],
            })],
        },
        fragment: Some(FragmentState {
            module: &shader,
            entry_point: Some("fs"),
            compilation_options: Default::default(),
            targets: &[Some(fmt.into())],
        }),
        primitive: Default::default(),
        depth_stencil: Some(DepthStencilState {
            format: depth,
            depth_write_enabled: Some(true),
            depth_compare: Some(CompareFunction::LessEqual),
            stencil: Default::default(),
            bias: Default::default(),
        }),
        multisample: Default::default(),
        multiview_mask: None,
        cache: None,
    });
    let tex = |w, h, format, usage| TextureDescriptor {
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
    };
    let target = d.create_texture(&tex(
        1280,
        720,
        fmt,
        TextureUsages::RENDER_ATTACHMENT | TextureUsages::COPY_SRC,
    ));
    let z = d.create_texture(&tex(1280, 720, depth, TextureUsages::RENDER_ATTACHMENT));
    let img = |path: &str| {
        let im = image::open(path).unwrap().into_rgba8();
        d.create_texture_with_data(
            &q,
            &tex(im.width(), im.height(), fmt, TextureUsages::TEXTURE_BINDING),
            TextureDataOrder::LayerMajor,
            &im,
        )
        .create_view(&Default::default())
    };
    let day = img("assets/Park.jpg");
    let night = img("assets/Floodlit.jpg");
    let sampler = d.create_sampler(&SamplerDescriptor {
        mag_filter: FilterMode::Linear,
        min_filter: FilterMode::Linear,
        ..Default::default()
    });
    let buf = |contents: &[u8], usage| {
        d.create_buffer_init(&BufferInitDescriptor {
            label: None,
            contents,
            usage,
        })
    };
    let mut f = vec![
        0f32,
        0.,
        1.,
        if std::env::args().len() > 1 { 1. } else { 0. },
        0.,
        0.22,
        0.,
        0.,
        0.,
        3.,
        0.,
        0.,
    ];
    for side in [1f32, -1.] {
        for (x, z) in [
            (-14.6, 0.),
            (-5., -5.),
            (-5., 5.),
            (if side > 0. { -0.6 } else { -3. }, 0.),
        ] {
            let yaw = if side > 0. { 0.22 } else { std::f32::consts::PI - 0.22 };
            f.extend([x * side, z * side, yaw, 0.]);
        }
    }
    f.resize(76, 0.);
    if std::env::args().len() > 1 {
        for i in 0..8 {
            f[15 + i * 4] = i as f32 * 1.45;
            f[46 + i * 4] = 1.;
        }
    }
    if std::env::args().len() > 2 {
        f[0] = 16.;
        f[1] = -2.;
        f[2] = 2.2;
        f[4] = 16.1;
        f[5] = 0.35;
        f[6] = -2.05;
        f[10] = 2.25;
    }
    if let Ok(path) = std::env::var("MATCH_FRAME") {
        let data = std::fs::read(path).unwrap();
        assert_eq!(data.len(), 304);
        f = data
            .chunks_exact(4)
            .map(|v| f32::from_le_bytes(v.try_into().unwrap()))
            .collect();
    }
    std::fs::create_dir_all("build").unwrap();
    let uniform = buf(
        &f.into_iter().flat_map(f32::to_le_bytes).collect::<Vec<_>>(),
        BufferUsages::UNIFORM | BufferUsages::COPY_DST,
    );
    let group = d.create_bind_group(&BindGroupDescriptor {
        label: None,
        layout: &pipe.get_bind_group_layout(0),
        entries: &[
            BindGroupEntry {
                binding: 0,
                resource: uniform.as_entire_binding(),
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
    let out = d.create_buffer(&BufferDescriptor {
        label: None,
        size: 1280 * 720 * 4,
        usage: BufferUsages::COPY_DST | BufferUsages::MAP_READ,
        mapped_at_creation: false,
    });
    let scene = if street {
        [("Street", "Blocks", 1), ("Kids", "Walk", 6)]
    } else {
        [("Ground", "Objects", 1), ("Kids", "Faces", 16)]
    };
    let meshes = scene.map(|(v, i, count)| {
        let read = |name: &str| std::fs::read(format!("assets/{name}.bin")).unwrap();
        let verts = buf(&read(v), BufferUsages::VERTEX);
        let bytes = read(i);
        assert_eq!(bytes.len() % 6, 0, "incomplete triangle in {i}");
        let indices = buf(&bytes, BufferUsages::INDEX);
        (verts, indices, u32::try_from(bytes.len() / 2).unwrap(), count)
    });
    let color_view = target.create_view(&Default::default());
    let depth_view = z.create_view(&Default::default());
    let draw = |encoder: &mut CommandEncoder| {
        let mut pass = encoder.begin_render_pass(&RenderPassDescriptor {
            color_attachments: &[Some(RenderPassColorAttachment {
                view: &color_view,
                resolve_target: None,
                depth_slice: None,
                ops: Operations {
                    load: LoadOp::Clear(Color::BLACK),
                    store: StoreOp::Store,
                },
            })],
            depth_stencil_attachment: Some(RenderPassDepthStencilAttachment {
                view: &depth_view,
                depth_ops: Some(Operations {
                    load: LoadOp::Clear(1.),
                    store: StoreOp::Discard,
                }),
                stencil_ops: None,
            }),
            ..Default::default()
        });
        pass.set_pipeline(&pipe);
        pass.set_bind_group(0, &group, &[]);

        for (verts, indices, index_count, count) in &meshes {
            pass.set_vertex_buffer(0, verts.slice(..));
            pass.set_index_buffer(indices.slice(..), IndexFormat::Uint16);
            pass.draw_indexed(0..*index_count, 0, 0..*count);
        }
    };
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
    let replay = std::env::var("REPLAY").ok().map(|p| std::fs::read(p).unwrap());
    if replay.is_some() || (street && std::env::var_os("STREET_CLIP").is_some()) {
        use std::io::Write;
        let mut raw = std::fs::File::create(if street { "build/street.rgba" } else { "build/match.rgba" }).unwrap();
        let count = replay.as_ref().map_or(288, |bytes| bytes.len()/304);
        for frame in 0..count {
            if let Some(bytes) = &replay {
                q.write_buffer(&uniform, 0, &bytes[frame*304..(frame+1)*304]);
            } else {
            let t = frame as f32 / 24.;
            q.write_buffer(&uniform, 0, &(10. - 1.6 * t).to_le_bytes());
            q.write_buffer(&uniform, 32, &t.to_le_bytes());
            let dark = ((t - 6.) / 1.2).clamp(0., 1.);
            q.write_buffer(&uniform, 12, &dark.to_le_bytes());
            }
            let mut commands = d.create_command_encoder(&Default::default());
            draw(&mut commands);
            commands.copy_texture_to_buffer(
                target.as_image_copy(),
                TexelCopyBufferInfo {
                    buffer: &out,
                    layout: TexelCopyBufferLayout {
                        offset: 0,
                        bytes_per_row: Some(5120),
                        rows_per_image: Some(720),
                    },
                },
                target.size(),
            );
            q.submit([commands.finish()]);
            out.slice(..).map_async(MapMode::Read, |r| r.unwrap());
            d.poll(PollType::wait_indefinitely()).unwrap();
            raw.write_all(&out.slice(..).get_mapped_range().unwrap()).unwrap();
            out.unmap();
        }
        return;
    }
    let mut encoder = d.create_command_encoder(&Default::default());
    draw(&mut encoder);
    encoder.copy_texture_to_buffer(
        target.as_image_copy(),
        TexelCopyBufferInfo {
            buffer: &out,
            layout: TexelCopyBufferLayout {
                offset: 0,
                bytes_per_row: Some(5120),
                rows_per_image: Some(720),
            },
        },
        target.size(),
    );
    q.submit([encoder.finish()]);
    out.slice(..).map_async(MapMode::Read, |r| r.unwrap());
    d.poll(PollType::wait_indefinitely()).unwrap();
    image::save_buffer(
        "build/diagnostic.png",
        &out.slice(..).get_mapped_range().unwrap(),
        1280,
        720,
        image::ColorType::Rgba8,
    )
    .unwrap();
}
