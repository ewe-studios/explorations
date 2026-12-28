# Where the GPU spends its time

Our paired test found a 14.97 percent median increase in wgpu scene time across 108 paired runs on the Apple M5. Five poses were slower under our decision rule. Four were inconclusive. None established equivalence within ten percent. This chapter explains which work stayed small and how to investigate the remaining difference.

## First draw a boundary around the work

```mermaid
flowchart LR
  A[Simulation] --> B[Pack and upload]
  B --> C[Vertex work]
  C --> D[Fragment work]
  D --> E[HUD]
  E --> F[Window composite]
  F --> G[Display]
  subgraph Timed stages
    C
    D
  end
```

The diagram shows data dependencies. Hardware may overlap stages. Vertex work moves corners. Fragment work colors candidate pixels inside triangles. Two GPUs could take identical time per corner and differ substantially when many triangles cover the same pixel.

The paired job freezes a pose in the Rust exercise and the editable Rive game. It leaves out the native HUD, window, simulation, sound and screenshots. The [live workload exercise](46-native-lab.md) measures some of those missing CPU costs separately.

### Why four timestamps?

Suppose vertices run from tick 10 through 40 and fragments from 35 through 85. The two durations sum to 80 ticks. The outer interval spans 75 ticks. Overlap counts twice in the sum. With a gap the reverse happens.

Rive's Metal implementation adds the two stage durations in `../rive-runtime/renderer/src/ore/metal/ore_context_metal.mm` around lines 1625–1646. We matched that definition. The standard pass timestamp pair in this wgpu Metal backend gives the outer interval. Comparing those two numbers could reward a gap or punish overlap.

`design/build_gpu_trial.py` lines 13–23

```python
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
```

The benchmark prepares a local copy of the hardware abstraction layer, the code that talks to Metal. Four consecutive slots belong to one frame. The first and last already exist. The change supplies the end of vertex processing and beginning of fragment processing.

`design/build_gpu_trial.py` lines 24–34

```python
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
```

The second change tells the query tracker that the inner slots are used. Without bookkeeping, a reserved result can look unwritten. The game itself uses the normal locked dependencies.

```mermaid
flowchart TD
  A[Four samples for each frame] --> B[Resolve GPU queries]
  B --> C[Copy to readable buffer]
  C --> D[Map after completion]
  D --> E[Reject invalid samples]
  E --> F[Sum two durations per frame]
  F --> G[Median of 180 frames]
  G --> H[Divide by paired Rive median]
```

`design/gpu_trial.rs` lines 1–15

```rust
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
```

`design/gpu_trial.rs` lines 19–29

```rust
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
```

Each unsigned 64-bit timestamp occupies eight bytes. A frame occupies 32. Resolve means writing query results into a buffer. Mapping grants the CPU access after the GPU finishes. The code skips warm-up rows and rejects missing values, sentinel maxima and non-increasing endpoints within a stage. A sentinel is a reserved value marking unusable data.

## Read a pair by hand

Open [the paired rows](../media/gpu-pairs.csv). For cut, pair one, divide 0.4951245 milliseconds by 0.444. The result is 1.1151. Subtract one and multiply by 100 to get 11.51 percent more stage time. Pair two gives only about 0.59 percent more. Repeating a measurement matters.

Each renderer ran 60 warm-ups and 180 measured frames per block. We alternated which went first. Nine poses times twelve pairs times 180 gives 19,440 measured frames per renderer. The comparison unit here is a pair of runs. Consecutive pairs can share thermal conditions. Treating all frames as independent votes would exaggerate precision.

For each pose, sort twelve ratios. Compare ranks three and ten with the interval 0.90 to 1.10. Both bounds must fit to establish equivalence. Street spans roughly 1.064 through 1.119. Its central ratio looks close, yet the upper bound crosses the limit. See [the complete results and uncertainty calculation](26-measure.md).

## Diagnose a slow celebration

These are medians of twelve wgpu stage medians in milliseconds. Each column can select different observations. Use the paired table for total times.

| Pose | Vertex | Fragment | Paired total ratio |
|---|---:|---:|---:|
| Street | 0.187 | 0.208 | 1.089 |
| Day | 0.381 | 0.422 | 1.183 |
| Net | 0.398 | 0.657 | 1.305 |
| Celebrate | 0.439 | 0.718 | 1.204 |

`Stadium.wgsl` lines 178–198

```wgsl
let z=row/max(1.,19.+row/38.);
    let ground=vec2(cam.x+(pixel.x-640.)*(1.-z/38.)/(60.*cam.z),cam.y+z);
    let horizon=415.-(11.+cam.y)*19.*cam.z/(1.+(11.+cam.y)/38.);
    // Keep the painted figures behind the touchline as the camera closes in.
    let distantZoom=1.+.34*(cam.z-1.);
    let u=.5+(pixel.x-640.)/(1224.*distantZoom)+cam.x*.006;
    let uv=vec2(1.-abs(1.-abs(u)),.885+(pixel.y-horizon)/(408.*distantZoom));
    let day=textureSampleLevel(daylight,linearSampler,uv,0.).rgb;
    let night=textureSampleLevel(floodlit,linearSampler,uv,0.).rgb;
    var scene=mix(day,night,dark);
    if(frame.play.z>0.){
        var glow=vec3(0.);
        for(var i=0;i<8;i++){
            let angle=f32(i)*.785398;
            let tap=uv+vec2(cos(angle),sin(angle))*.006;
            glow+=mix(textureSampleLevel(daylight,linearSampler,tap,0.).rgb,textureSampleLevel(floodlit,linearSampler,tap,0.).rgb,dark);
        }
        scene=mix(scene,glow*.125,.87);
    }
    return vec4(mix(scene,turf(ground),smoothstep(horizon-7.,horizon+12.,pixel.y)),1.);
}
```

Trace the background. A camera zoom of two scales the distant layer by only 1.34. Its figures grow more slowly than nearby players. Sampling two paintings and interpolating them makes nightfall continuous.

During a goal the shader also visits eight neighboring coordinates. Each visit reads both paintings. That makes eighteen texture sampling expressions per execution of this path including the original two. The factor 0.125 averages eight neighbors. This count describes shader logic. Texture caches, compiler choices and which fragments execute determine memory traffic.

**Key insight.** The extra samples suggest a reason celebrations are expensive in both hosts. Both use that shader. Those samples alone cannot explain why the hosts differ. The Rive run exposes a combined stage summary, so the table cannot isolate a Rive fragment deficit.

A useful next experiment would hold the net pose fixed and disable only those eight taps in both test builds. Compare each host against its own baseline. If both improve equally while their gap remains, investigate generated shaders and pass configuration. Preserve screenshots because a faster blurred background can still be the wrong picture. This experiment remains a proposal.

For a 60 Hz display one refresh lasts about 16.67 milliseconds. A median scene sum near one millisecond leaves other work to measure. It cannot establish sustained frame delivery or the time from a press to a visible kick.
