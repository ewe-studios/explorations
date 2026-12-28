    let size = u64::from(TOTAL)*32;
    let make = |usage| d.create_buffer(&BufferDescriptor{
        label:None, size, usage, mapped_at_creation:false
    });
    let resolve = make(BufferUsages::QUERY_RESOLVE | BufferUsages::COPY_SRC);
    let read = make(BufferUsages::COPY_DST | BufferUsages::MAP_READ);
    for i in 0..TOTAL {
        let mut cmd=d.create_command_encoder(&Default::default());
        draw(&mut cmd,i);
        q.submit([cmd.finish()]);
    }
    d.poll(PollType::wait_indefinitely()).unwrap();
    let mut cmd=d.create_command_encoder(&Default::default());
    cmd.resolve_query_set(&stamps,0..TOTAL*4,&resolve,0);
    cmd.copy_buffer_to_buffer(&resolve,0,&read,0,size);
    cmd.copy_texture_to_buffer(target.as_image_copy(),TexelCopyBufferInfo {
        buffer:&out, layout:TexelCopyBufferLayout{offset:0,bytes_per_row:Some(5120),rows_per_image:Some(720)}
    },target.size());
    q.submit([cmd.finish()]);
    for b in [&read,&out] {
        b.slice(..).map_async(MapMode::Read,|r| r.unwrap());
    }
    d.poll(PollType::wait_indefinitely()).unwrap();
    let raw=read.slice(..).get_mapped_range().unwrap();
    for row in raw.chunks_exact(32).skip(WARM as usize) {
        let t:Vec<_>=row.chunks_exact(8).map(|v|u64::from_le_bytes(v.try_into().unwrap())).collect();
        assert!(t.iter().all(|&x| x!=0 && x!=u64::MAX) && t[1]>t[0] && t[3]>t[2],"{t:?}");
        println!("STAMP {} {} {} {}",t[0],t[1],t[2],t[3]);
    }
    image::save_buffer("build/gpu-trial/frame.png",&out.slice(..).get_mapped_range().unwrap(),1280,720,image::ColorType::Rgba8).unwrap();
}
