# Measure the same frame twice

The Rust program draws the editable football scene without loading Rive. It consumes the remake’s shader source, meshes, textures and 304 bytes of state. The two hosts record their own drawing commands. This isolates one question. Can a second renderer turn those inputs into a recognizable football frame? Comparing the cost of two complete games would require more work.

![The cut fixture rendered by the independent program](../media/cut.png)

## Read a frame time

Imagine drawing sixty pictures in one second. One second holds 1,000 milliseconds. Divide 1,000 by 60 and each picture gets about 16.67 milliseconds. One picture that takes 100 milliseconds uses about six of those intervals. A smooth-looking movie saved to disk can hide that delay. The movie player shows the saved pictures on its own clock.

To see why one number is insufficient, sort five times of 8, 9, 10, 11 and 90 milliseconds. The middle is 10. The slowest picture still takes nine times as long. The percentile rule below selects 90 for this tiny sample. Repeated trials give a better view of rare stalls.

## Know what the number covers

The historical run in `build/measurement.log` produced the following measurements. The log records the adapter and result. It lacks hashes for the shader, mesh files and snapshot. Treat this as a record of that run. Later edits to the camera or player animation change the workload. The illustration above shows the test pose and does not establish the measured revision. The program used a debug build and a software graphics device. SwiftShader runs graphics work on the central processor. This run measures that path. The machine's Metal device was inaccessible from the session.

| Setting | Recorded value |
|---|---|
| Input | design/frames/cut.bin |
| Graphics library | wgpu 30.0.2 |
| Backend | Vulkan through SwiftShader Device, LLVM 10.0.0 |
| Color and depth | 1280 by 720, four bytes per pixel for each attachment |
| Warmup | 3 frames |
| Measured | 120 identical frames, each waited for completion |
| Median as reported by the program | 102.34 milliseconds |
| 95th percentile | 157.99 milliseconds |
| Rive hardware comparison | Absent in this historical run. See the nine paired trials below. |

At 60 refreshes each second, a new picture has about 16.67 milliseconds to arrive. The measured median exceeds that interval by a factor of about 6.14. Even a fast graphics device can miss the deadline if a host blocks on loading a texture. A software rendering number cannot predict the result on a particular graphics chip.

## Check the current camera revision

The updated run in [the measurement record](../media/measurement.txt) includes the hashes of the executable, dependency lock, shader, assets and cut snapshot. On SwiftShader the program reported 83.46 milliseconds at the median and 95.71 at the 95th percentile across 120 synchronized frames. The adapter reports a central processing unit as the rendering device. The current local debug executable differs from the recorded executable hash. The recorded shader, assets, cut frame, lockfile and Rust source match the checked files. A separate run in `build/updated-times.log` produced 139.61 and 1113.13 milliseconds. The log alone cannot identify the cause of the difference. Do not infer a speedup from the historical table. The camera changed and the runs did not control machine load.

Before optimizing, repeat with an idle machine and record at least three runs per version. Alternate the versions to reduce bias from temperature or load drift. Compare image output before reporting timing. An optimization that skips the grass or accidentally omits a player changes the question.

## Repeat the experiment

Run these commands from the directory containing Stadium.wgsl. Rust and Cargo are necessary here. Cargo reads the build description and the locked dependency versions. A first build needs the dependencies available locally or access to the package registry. The example enables Metal and Vulkan portability. The dependency list appears in `design/shader-check/Cargo.toml:5–8`.

```toml
[dependencies]
wgpu = { version="30",default-features=false,features=["metal","vulkan-portability","wgsl","std"] }
image = { version="0.25",default-features=false,features=["jpeg","png"] }
pollster="0.4"
```

Use an existing input when comparing renderer changes. Regenerating inputs also incorporates any simulation changes. The final command copies the result before a later run can overwrite it.

```sh
unset STREET STREET_CLIP REPLAY
MATCH_FRAME=design/frames/cut.bin FRAME_COUNT=120 cargo run --locked --manifest-path design/shader-check/Cargo.toml
cp build/diagnostic.png build/measured-cut.png
```

Check the printed adapter first. An adapter represents a graphics implementation available to the program. The program requests a device without creating a display window. The device accepts resources. Its queue accepts commands. See `design/shader-check/src/main.rs:3–7`.

```rust
    let inst = Instance::new(InstanceDescriptor::new_without_display_handle());
    let a = pollster::block_on(inst.request_adapter(&Default::default())).unwrap();
    println!("{:?}", a.get_info());
    let (d, q) = pollster::block_on(a.request_device(&Default::default())).unwrap();
```

On the study machine the following environment selected the software driver bundled with the installed Chrome application. This is a native process. It does not open Chrome. Use this only to reproduce the software path. Run hardware tests from a clean terminal. Library paths and available drivers vary between installations.

```sh
unset STREET STREET_CLIP REPLAY
lib='/Applications/Google Chrome.app/Contents/Frameworks/Google Chrome Framework.framework/Libraries'
VK_ICD_FILENAMES="$lib/vk_swiftshader_icd.json" DYLD_LIBRARY_PATH="$lib" MATCH_FRAME=design/frames/cut.bin FRAME_COUNT=120 cargo run --locked --manifest-path design/shader-check/Cargo.toml
```

To test the street supply both the scene selector and its matching input. The program treats the presence of STREET as true. Remove the variable entirely to return to the pitch. The street and pitch share a layout with different meanings for some numbers.

```sh
unset STREET_CLIP REPLAY FRAME_COUNT
STREET=1 MATCH_FRAME=design/frames/street.bin cargo run --locked --manifest-path design/shader-check/Cargo.toml
cp build/diagnostic.png build/measured-street.png
```

The branch in `design/shader-check/src/main.rs:174–178` chooses both the geometry and the number of instances. Switching only the shader would apply street material rules to grass and goalposts. Switching only the data would leave the wrong number of people.

```rust
    let scene = if street {
        [("Street", "Blocks", 1), ("Kids", "Walk", 6)]
    } else {
        [("Ground", "Objects", 1), ("Kids", "Faces", 16)]
    };
```

## Watch a complete walk

Open the [twelve second street sequence](../media/street.mp4) locally. The camera samples the same route at 24 frames each second. The recording sends the lighting key at frame 144, six seconds into the walk. See `design/Capture.luau:14–32`. The optional raw diagnostic below uses a linear fade instead. The game waits for the player to request that change. The recorded sound mix follows the simulated events. It omits the buttons and the loop fade.

A still sample cannot expose sliding feet or a discontinuity when the ball returns to the hand. Watch the lower edge of the nearest tire and follow one patch of sunlight. Then follow the left arm of the nearest child. The grip uses an approximate joint angle. A constrained wrist would need to solve for the elbow and shoulder from the handle position each step.

At `design/shader-check/src/main.rs:241–255`, a supplied `REPLAY` file takes precedence and replaces all 304 bytes each frame. The optional street generator without that file updates just three numbers. Byte zero holds camera travel. Byte 32 holds time. Byte 12 holds the fraction of night lighting. The queue copies these values ahead of the draw.

```rust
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
```

The command below produces 288 raw frames. Reserve about 1.1 gigabytes of free space. Each frame contains 3,686,400 bytes. Encode the raw stream with FFmpeg. Tell the encoder the size, order and cadence because a raw file lacks a header.

```sh
unset REPLAY FRAME_COUNT
STREET=1 STREET_CLIP=1 MATCH_FRAME=design/frames/street.bin cargo run --locked --manifest-path design/shader-check/Cargo.toml
ffmpeg -f rawvideo -pixel_format rgba -video_size 1280x720 -framerate 24 -i build/street.rgba -an -c:v libx264 -crf 17 -pix_fmt yuv420p -movflags +faststart build/walk.mp4
```

The movie plays at the requested cadence regardless of the time each frame took to compute. Exclude the capture branch from timing runs.

## Account for every byte

The test in `Replay.luau:9–19` writes four pieces of 76 bytes each. Each byte becomes two hexadecimal digits. The capture script at `design/frames.py:10–14` checks the sequence numbers before joining the pieces. Rebuild the samples with `python3 design/frames.py` when studying a new move. This command runs the Rive tests. The Rust renderer itself uses only the resulting files.

```python
for label in ['day','drive','cut','strike','net','celebrate','street','stroll','street-night']:
    parts = re.findall(r'MATCH_FRAME '+label+r' (\d) ([0-9a-f]{152})',log)
    assert [int(i) for i,_ in parts] == list(range(4)), log
    (out/(label+'.bin')).write_bytes(bytes.fromhex(''.join(h for _,h in parts)))
print('Saved nine 304-byte frames to',out)
```

The input consists of 76 floating point values. Four bytes per value give 304 bytes. The loader in `design/shader-check/src/main.rs:133–140` groups the bytes in fours and interprets the least significant byte first. A wrong file of the right length can pass this check. Keep the frame name with its scene and inspect the values too.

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

For the first street sample expect approximately 8.4 in position zero and one in position eight. For the match the first four values mean camera position, depth, magnification and night mix. A black screen is easier to debug after a quick check for a zero magnification or a nonfinite value.

```python
from pathlib import Path
from struct import unpack
from math import isfinite
for file in sorted(Path('design/frames').glob('*.bin')):
    values = unpack('<76f', file.read_bytes())
    assert all(map(isfinite, values))
    print(file.stem, values[:4], values[8:12])
```

```mermaid
flowchart LR
 A[One sequence of inputs] --> B[Match test]
 B --> C[Pack frame]
 C --> D[Saved bytes]
 D --> E[Rust uniform]
 A --> K[Live match at identical steps]
 K --> L[Pack live state independently]
 L --> F[Live Rive uniform]
 G[Same mesh and shader] --> H
 G --> I
 E --> H[Native image]
 F --> I[Rive image before overlay]
 H --> J[Compare]
 I --> J
```

The right branch requires a live capture with the same inputs. A screenshot with a score strip contains extra pixels. Masking the strip removes one mismatch but leaves color conversion, image scaling and timing to control. Prefer a capture of the canvas before the interface draws.

## Measure the image difference first

Run the diagnostic from the project root. Save each candidate before running the next. The example below uses FFmpeg to decode two images into red, green, blue and opacity bytes. Validate that both files are 1280 by 720 before comparing. For a first check, use the same file twice. The result should contain three zeros.

```python
from pathlib import Path
from subprocess import check_output

def rgba(file):
    pixels = check_output([
        'ffmpeg', '-v', 'error', '-i', str(file), '-frames:v', '1',
        '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'
    ])
    assert len(pixels) == 1280*720*4
    return pixels

def compare(a, b, threshold=2):
    assert len(a) == len(b) and len(a) > 0
    differences = [abs(x-y) for x, y in zip(a, b)]
    bad = sum(max(differences[i:i+4]) > threshold
              for i in range(0, len(a), 4))
    return max(differences), sum(differences)/len(a), bad/(len(a)//4)

a = rgba(Path("design/cut.png"))
print(compare(a, a))
b = bytearray(a)
b[0] ^= 255
print(compare(a, b))
```

The second check changes one channel in one pixel. The first number should become positive. The mean can remain extremely small because it divides by 3,686,400 channel values. The fraction counts pixels where any channel exceeds two byte levels. For an initial channel of 127 or 128 the inversion changes only one level, which is below that threshold.

Replace `b` with a second capture decoded by `rgba`. Pick a threshold before examining the results. Confirm the same row orientation, crop, color convention and alpha representation first. A uniform midtone error suggests a color conversion. Double silhouettes suggest a camera or timing difference. Errors around one player's joints suggest a pose mismatch. Use a smaller crop to test the hypothesis before changing rendering code.

A comparison between a file and itself verifies the checker. It supplies no evidence of agreement between renderers. The following experiment uses two independent captures.

## Place the timer

The program creates resources before entering the loop at `design/shader-check/src/main.rs:219–240`. It starts a clock for each sample. The clock includes command recording, queue submission and a blocking wait. Waiting serializes the samples. It prevents one delayed frame from hiding behind a later submission.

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
```

The first three iterations let the implementation complete some one time work. They cannot guarantee that all caches are warm. Record startup separately if the first menu appearance matters. Sort the durations to find which frame times cover most samples.

```rust
        samples.sort_by(f64::total_cmp);
        println!(
            "{} synchronized frames, median {:.2} ms, p95 {:.2} ms",
            n,
            samples[n / 2],
            samples[(n * 95).div_ceil(100) - 1]
        );
```

For 120 samples the program uses index 60 for the median. This selects the upper middle sample. A conventional median averages indices 59 and 60. The 95th percentile selects index 113. At least 114 of the sorted samples finish within that reported duration. Six samples can take longer.

**Key insight.** A blocking wait answers how long a single submission takes to finish from the host's perspective. A game can overlap work on consecutive frames. Measure both latency and sustained delivery before choosing an optimization.

```mermaid
sequenceDiagram
 participant Host
 participant Queue
 participant Device
 Host->>Host: Start clock and record
 Host->>Queue: Submit
 Queue->>Device: Execute
 Host->>Device: Wait
 Device-->>Host: Completed
 Host->>Host: Save elapsed time
 Host->>Host: After all samples record a new draw
 Host->>Host: Record texture copy after draw
 Host->>Queue: Submit both commands
 Host->>Host: Request mapping and poll device
 Host->>Host: Save mapped pixels
```

With replay and street capture disabled, the saved picture comes from another draw after timing ends. See `design/shader-check/src/main.rs:278–303`. It copies 1280 pixels of four bytes per row. A 5120 byte row is already a multiple of 256. At another width round each row up to the required alignment and remove padding before encoding the picture.

```rust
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
```

The read request completes asynchronously. The final wait lets the callback finish. The encoded image contains 720 rows in red, green, blue and alpha order. This part includes file output. Keeping it outside the timed section avoids charging each frame for a screenshot.

```rust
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
```

## Test a performance hypothesis

Suppose a goal appears slower because of the blurred park. A kickoff and goal also differ in pose and camera. Start with `net.bin` and compare identical inputs in two experimental builds that differ only in the blur calculation. Check the image difference first. Expect the painted region to change and the net geometry to stay fixed. If the frames disagree elsewhere, resolve that mismatch before attributing any timing change.

Use three alternating pairs of runs with the same adapter, build profile and frame count. Save each adapter line and the two reported statistics. Use a fresh filename for each trial. Record the inputs alongside the timings.

```sh
shasum -a 256 design/shader-check/Cargo.lock design/shader-check/src/main.rs Stadium.wgsl design/frames/net.bin assets/Ground.bin assets/Objects.bin assets/Kids.bin assets/Faces.bin assets/Park.jpg assets/Floodlit.jpg
```

For a projected example, assume a 12 millisecond frame spends four milliseconds on the background. Halving that part saves two milliseconds. The new frame takes ten milliseconds, a speedup of 1.2 times under a serial cost model. This is an illustration with invented durations. Actual overlap between processors can reduce the benefit. If drawing finishes earlier and presentation still waits for the same refresh, input latency can remain unchanged.

The installed wgpu sources define query resolution at `wgpu-30.0.2/src/api/command_encoder.rs:233` and tick length at `wgpu-30.0.2/src/api/queue.rs:302`. To isolate graphics execution in a port, request timestamp-query support only if the adapter advertises it. Write timestamps at the beginning and end of the scene pass. Resolve the query set into a buffer and copy the result to a readable staging buffer. Map an older buffer once it completes. Rotate several buffers so that reading a result never stalls the frame under test. Subtract the two ticks and multiply by `queue.get_timestamp_period()` to get nanoseconds. Reject invalid or reversed samples. Keep the host timer too. A short graphics interval with a long host wait points toward scheduling or queued work.

## Compare implementations fairly

Use the same machine, power mode, adapter, pixel format, sample count, resolution and camera. Save the exact dependency versions and shader files. Run several trials in alternating order. Record the median and slow tail of each trial. Compare a fixed pose before comparing a moving game.

1. Verify the picture. Align the two color images and compare matching pixels. Log the largest channel difference, mean absolute difference and the fraction over a declared tolerance. Check silhouettes, net openings and shadows separately.
2. Measure the drawing work. Use timestamp queries on supported devices around equivalent passes. Convert ticks with the device period. Report unsupported queries as unavailable. A host stopwatch includes scheduling time.
3. Add motion. Replay the same input bytes in order. Include per frame uploads and camera movement. Compare the [kick sequence](24-replay.md) with the quieter approach.
4. Add the interface. Count text layout, path rendering and the final image composite. Follow [vector performance](13-performance.md) to explain changes in clipping, shape overlap and memory traffic.
5. Measure controls through presentation. Record the time from a key event to the first displayed response. A fast drawing pass can coexist with slow input delivery.

For a first live diagnostic use the Rive commands below. The default scene now starts on the street. A benchmark of that scene cannot serve as the match number. Use an equivalent match fixture for the paired trial. A release build of Rust also needs its own baseline.

```sh
unset STREET STREET_CLIP REPLAY FRAME_COUNT MATCH_FRAME
rive . --screenshot --advance=1
rive . --bench=120 --gpu-times
cargo run --release --locked --manifest-path design/shader-check/Cargo.toml
```

The last command illustrates a release build with default inputs. Supply MATCH_FRAME and FRAME_COUNT as above for timed comparisons. No hardware speed ratio follows from these commands alone. The current experiment establishes that the custom drawing layer runs in a second environment. It leaves the cost of equivalent vector composition, interactive simulation and presentation open.

## A paired frame on the Apple M5

Freeze both programs at the same instant. In a temporary copy of the project we start at kickoff, hold right for 0.62 seconds, add down and the space bar for 0.37 seconds and stop advancing the simulation. We ask Field.draw to draw the field directly. That keeps the menu, score strip and buttons out of this experiment. The real project stays unchanged.

The live shader receives 304 bytes. That is 76 numbers at four bytes each. Printing them in four rows just before the upload gives a way to compare every bit with the Rust input. All four rows match the cut fixture. Both output images measure 1,280 by 720. A comparison of the decoded red, green, blue and opacity bytes gives the following results.

| Question | Answer |
|---|---|
| Did every pixel match? | 278,679 of 921,600 pixels differed in at least one channel. |
| How many crossed the two-level threshold above? | 24,478 pixels, about 2.66 percent. |
| How large was the average absolute difference across all four channels? | 0.184 on a scale from 0 to 255. |
| How bad was the largest individual channel difference? | 42 levels. The opacity channel matched everywhere. |

[Open the Rive capture](../media/rive-cut.png) and [open the wgpu capture](../media/metal-cut.png). A small average can hide a large local difference. For example, a thin bright line displaced by one pixel can affect a small fraction of the image while changing the appearance of the whole line. Identical inputs rule out a different simulated player position. They leave texture decoding, sampling, shader compilation and the final image transfer to investigate.

The [recorded timings and hashes](../media/metal-pair.txt) cover 120 frames per host. Rive reports a median of 0.406 milliseconds for the depth-enabled GPU pass and 0.414 milliseconds for its render timer. These intervals can overlap. Adding them would double count work. The Rust loop waits for the device to finish each submitted frame and records a median of 1.01 milliseconds and a 95th percentile of 2.10 milliseconds. The latter describes the sample at rank 114 of 120 after sorting from shortest to longest. It includes the wait. Dividing these numbers would compare two different clocks. Neither run measures a complete game with simulation, presentation and user input.

To repeat the trial, build the Rust program, install NumPy and Pillow for the comparison and run the script in the game directory. Keep the captures from one run together. Timing varies with other activity.

```sh
cargo build --locked --manifest-path design/shader-check/Cargo.toml
bash design/metal_pair.sh
```

## Does wgpu take the same GPU time as Rive?

**The paired runs do not establish parity.** Five of nine poses took more than ten percent longer in wgpu by the rule below. Four remain inconclusive and none met the equivalence criterion. For the cut used earlier, the median paired difference was 14.4 percent. The largest was 30.5 percent for the net pose.

This experiment measures the remake's 3D drawing pass, frozen at nine poses. Both programs use the same M5, the same two WGSL shader sources, the same mesh and texture files, the same per-pose 304 bytes, a 1280 by 720 color target, single sampling and depth testing. The street draws the street mesh once and six character instances. The match draws the ground once and sixteen instances of the player mesh. The final column below counts pixels whose decoded channel values differ by more than two levels. That checks the pictures separately from timing.

### Put the clocks in the same place

Imagine a runner who runs for four seconds, waits for two and runs for another three. A stopwatch left on shows nine seconds. Adding the two running intervals gives seven. The GPU can also overlap work. In that case a sum can be larger than the elapsed span. Using the same clock definition is essential.

Rive's Metal backend in renderer/src/ore/metal/ore_context_metal.mm at lines 1551–1569 records four timestamps. At lines 1625–1646 it subtracts each start from its corresponding end and adds the two durations. The first interval covers vertex processing, which positions geometry. The second covers fragment processing, which computes color for samples. The Rive CLI gives us the median of that sum for a named pass.

Stock wgpu 30.0.2 exposes the start of vertex processing and the end of fragment processing through its pass timestamp descriptor. The local benchmark adds the two inner samples to the Metal attachment in a disposable copy of wgpu-hal. It also records the two additional query writes in wgpu-core. Without the second change the readback can contain zeros for slots the query tracker considers unused. The program waits for the batch to finish before resolving the results. Missing and reversed samples abort the run. The renderer source and shared Cargo registry stay unchanged.

For each Rust frame we add the two durations in nanoseconds and divide by one million to get milliseconds. We take the median only after adding the stages for each frame. A median of two separate lists can select two different frames. The CSV includes those separate stage medians for diagnosis.

### Decide how close counts

We chose a margin of ten percent before the timed runs. It is a practical choice for this comparison. Each pair uses one 180-frame run per renderer after 60 warm-up frames per run. The first renderer alternates across 12 pairs per pose. That gives 19,440 measured frames per renderer. Each pair supplies one ratio, wgpu median divided by Rive median. A value of 1.15 means the wgpu pass took 15 percent more GPU time.

| Pose | Rive ms | wgpu ms | Median ratio | Middle range | Decision | Pixels over two levels |
|---|---:|---:|---:|---:|---|---:|
| cut | 0.6690 | 0.7685 | 1.144 | 1.109–1.206 | slower | 2.66% |
| street | 0.3580 | 0.3972 | 1.089 | 1.064–1.119 | inconclusive | 1.28% |
| day | 0.6675 | 0.8016 | 1.183 | 1.124–1.268 | slower | 2.90% |
| street-night | 0.3660 | 0.4006 | 1.081 | 1.043–1.103 | inconclusive | 0.94% |
| strike | 0.6350 | 0.7425 | 1.169 | 1.067–1.272 | inconclusive | 1.92% |
| drive | 0.6680 | 0.7729 | 1.151 | 1.107–1.204 | slower | 2.84% |
| stroll | 0.3270 | 0.3858 | 1.135 | 1.086–1.318 | inconclusive | 1.48% |
| net | 0.8455 | 1.0712 | 1.305 | 1.225–1.357 | slower | 0.25% |
| celebrate | 0.9580 | 1.1498 | 1.204 | 1.157–1.353 | slower | 0.10% |

The first two columns are medians over runs. The ratio column preserves the pairing, so dividing those first two numbers need not reproduce it. Sort the 12 ratios from smallest to largest and take the third and tenth as bounds. We require the entire range inside 0.90 through 1.10 to call a pose within tolerance. A lower bound above 1.10 means slower. A range that overlaps the boundary leaves the result inconclusive. Use the unrounded values for this decision.

Why those two ranks? For independent pairs with a stable continuous distribution, each ratio has an even chance of falling on either side of its true median. Of 4,096 equally likely ways to place twelve observations on two sides, 1 + 12 + 66 ways put at most two observations on one particular side. Counting both tails leaves about 96.1 percent coverage for one pose. GPU frequency, shared system load and consecutive runs on one machine can violate independence. Treat these as empirical ranges. They carry no joint confidence guarantee across nine poses.

### Reproduce or challenge the result

[Download the per-run table](../media/gpu-pairs.csv) or [inspect the timestamps and Rive pass summaries](../media/gpu-trials.json). Rive supplies a summary per block. Individual Rive frame times cannot be reconstructed from it. The benchmark launches a Rust process per block and keeps the Rive process alive for each pose. Startup, screenshots, shader compilation, the final Rive composition, presentation, CPU simulation and readback are outside the timed stages. Queue depth, power state and background activity can still influence the GPU during a pass. The results apply to these release builds and work on this device.

Run from the game directory on the measured Mac with the locked Cargo dependencies cached. The build script creates its private instrumentation in build/gpu-trial. The last two commands let you independently recalculate the table from a saved run.

```sh
python3 design/build_gpu_trial.py
python3 design/gpu_trial.py
python3 design/gpu_trial.py --read build/gpu-trial/trials.json
python3 design/verify_gpu_trial.py build/gpu-trial/trials.json build/gpu-pairs.csv
```

[Inspect the stage costs](45-native-cost.md) and [reproduce the native CPU and upload measurements](46-native-lab.md).
