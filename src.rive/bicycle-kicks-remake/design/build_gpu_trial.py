"""Build a disposable, four-counter Metal probe from the locked renderer."""
import os, pathlib, shutil, subprocess
P=pathlib.Path
project=P('design/shader-check')
work=P('build/gpu-trial').resolve()
work.mkdir(parents=True,exist_ok=True)
src=next((P.home()/'.cargo/registry/src').glob('*/wgpu-hal-30.0.2'))
hal=work/'hal'
shutil.copytree(src,hal,dirs_exist_ok=True)
def replace(text,a,b):
    assert text.count(a)==1,a
    return text.replace(a,b)
p=hal/'src/metal/command.rs'
s=p.read_text()
marker='''                    sba_descriptor.setStartOfVertexSampleIndex(
                        timestamp_writes'''
s=replace(s,marker,'''                    let i = timestamp_writes.beginning_of_pass_write_index.unwrap();
                    assert_eq!(i % 4, 0);
                    assert_eq!(timestamp_writes.end_of_pass_write_index, Some(i+3));
                    sba_descriptor.setEndOfVertexSampleIndex((i+1) as _);
                    sba_descriptor.setStartOfFragmentSampleIndex((i+2) as _);
'''+marker)
p.write_text(s)
core=work/'core'
shutil.copytree(src.parent/'wgpu-core-30.0.2',core,dirs_exist_ok=True)
p=core/'src/command/render.rs'
marker='            record_pass_timestamp_writes(tw, query_set_writes);'
p.write_text(replace(p.read_text(),marker,'''            let start=tw.beginning_of_pass_write_index.unwrap();
            assert_eq!(tw.end_of_pass_write_index, Some(start+3));
            for n in [start+1,start+2] {
                pending_query_resets.use_query_set(query_set,n);
                crate::command::query::record_query_write(query_set_writes,query_set,n);
            }
'''+marker))
shutil.copyfile(project/'Cargo.lock',work/'Cargo.lock')
(work/'Cargo.toml').write_text((project/'Cargo.toml').read_text()+'\n[patch.crates-io]\nwgpu-hal = {path="hal"}\nwgpu-core = {path="core"}\n')
(work/'src').mkdir(exist_ok=True)
s=(project/'src/main.rs').read_text()
s=replace(s,'a.request_device(&Default::default())','a.request_device(&DeviceDescriptor { required_features: Features::TIMESTAMP_QUERY, ..Default::default() })')
s=replace(s,'let draw = |encoder: &mut CommandEncoder| {','''assert_eq!(a.get_info().backend, Backend::Metal);
    const WARM: u32 = 60;
    const COUNT: u32 = 180;
    const TOTAL: u32 = WARM + COUNT;
    let stamps = d.create_query_set(&QuerySetDescriptor {
        label: None, ty: QueryType::Timestamp, count: TOTAL*4,
    });
    let draw = |encoder: &mut CommandEncoder, i:u32| {''')
s=replace(s,'encoder.begin_render_pass(&RenderPassDescriptor {','''encoder.begin_render_pass(&RenderPassDescriptor {
            timestamp_writes: Some(RenderPassTimestampWrites{
                query_set: &stamps, beginning_of_pass_write_index: Some(i*4),
                end_of_pass_write_index: Some(i*4+3),
            }),''')
s=replace(s,'LoadOp::Clear(Color::BLACK)','LoadOp::Clear(Color{r:0.04,g:0.09,b:0.14,a:1.0})')
s=s[:s.index('    if let Ok(raw) = std::env::var("FRAME_COUNT")')]+(P('design/gpu_trial.rs')).read_text()
(work/'src/main.rs').write_text(s)
env=os.environ.copy()
for k in ('CARGO_PROFILE_DEV_CODEGEN_BACKEND','CARGO_PROFILE_UAT_CODEGEN_BACKEND'):
    env.pop(k,None)
subprocess.run(['cargo','build','--offline','--release','--manifest-path',work/'Cargo.toml'],env=env,check=True)
