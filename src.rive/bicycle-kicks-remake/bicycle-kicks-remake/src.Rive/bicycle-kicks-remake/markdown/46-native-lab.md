# Reproduce a match and audit every upload

A scripted 230-redraw match lets us count the data sent to wgpu and time the CPU work that builds it. You can reproduce those counts without opening a window. A separate window test captures the pictures.

![The final night capture during the celebration](../media/native-night.png)

## Choose the question first

| Question | Tool | Unit |
|---|---|---|
| Did the native app score and survive resizing? | [Window log](../media/native-final-smoke.log) and captures | Game state and physical pixels |
| How much changing data did the renderer prepare? | [Frame trace](../media/live-cost.csv) | Bytes per redraw |
| How long did the CPU take to simulate and prepare data? | [Batch report](../media/live-cost.txt) | Microseconds per redraw averaged over a run |
| How much GPU time did the matched 3D passes consume? | [Paired experiment](45-native-cost.md) | Milliseconds of summed stages |

```mermaid
flowchart LR
  A[Same scripted actions] --> B[Window test]
  A --> C[CPU exercise]
  B --> D[Renderer and sound]
  D --> E[Five PNG captures]
  C --> F[Game and HUD modules]
  F --> G[Byte counts and timings]
```

## Run from the game root

The first command builds the CPU exercise and writes `build/live-cost.csv`. The second checks the deterministic trace against this edition. The last opens a native window, resizes it, saves five images and exits. Run `./native/run.sh` without arguments to play freely.

```sh
python3 design/live_cost.py
cmp build/live-cost.csv src.Rive/bicycle-kicks-remake/media/live-cost.csv
./native/run.sh --smoke
```

The comparison checks every recorded digit. Different floating-point implementations can change the last decimal. Inspect the first differing row before treating a mismatch as a rules change.

The helper locates the compiled libraries reported by the locked release build. It uses the shared Cargo target. The exercise compiles the actual simulation and HUD modules. This avoids maintaining a second implementation of the kick.

`design/live_cost.rs` lines 1–16

```rust
// Documentation probe. Compile against the actual game modules without a window.
#![allow(dead_code)]
#[path = "../native/src/game.rs"]
mod game;
#[path = "../native/src/hud.rs"]
mod hud;
use game::{Action::*, Game};
use hud::{Hud,Vertex};
use std::{hint::black_box, time::Instant};

fn main() {
    let (mut ui, atlas) = Hud::new();
    assert_eq!(atlas.len(), 1024 * 1024);
    assert_eq!(size_of::<Vertex>(), 20);
    let mut samples = vec![];
    println!("frame,ball_x,ball_z,height,goal,vertices,upload_bytes");
```

`native/src/main.rs` lines 202–244

```rust
fn smoke_step(&mut self, event_loop: &ActiveEventLoop) -> Option<&'static str> {
    use Action::*;
    let w = self.window.as_ref().unwrap();
    let g = &mut self.game;
    match self.frames {
        0 => {
            let _ = w.request_inner_size(LogicalSize::new(770, 600));
        }
        20 => return Some("build/native-menu.png"),
        25 => {
            g.action(Start, true);
            g.action(Right, true);
        }
        55 => {
            assert!(g.ours() && g.ball.x > 2.);
            return Some("build/native-run.png");
        }
        57 => {
            g.action(Right, false);
            g.action(Bike, true);
        }
        86 => return Some("build/native-flip.png"),
        125 => {
            assert_eq!(g.score[0], 1);
            return Some("build/native-goal.png");
        }
        142 => {
            let _ = w.request_inner_size(LogicalSize::new(1040, 480));
            g.action(Night, true);
        }
        213 => return Some("build/native-night.png"),
        230 => {
            eprintln!(
                "Smoke passed, {} frames in {:.2}s",
                self.frames,
                self.started.elapsed().as_secs_f32()
            );
            event_loop.exit();
        }
        _ => {}
    }
    None
}
```

The window test chooses actions before simulation. At 25 it starts and moves right. At 55 it checks possession and progress. At 57 it releases Right and requests the bicycle kick. At 125 it checks the score. At 142 it requests a new window size and night lighting.

The recorded Metal run used an Apple M5. It reported 17 sound effects ready and zero controllers. The operating system reported several physical sizes including 1540 by 1200 and 1454 by 1698. The run finished in 3.91 seconds including captures. That elapsed time includes unrelated overhead and says little about maximum throughput.

`native/src/render.rs` lines 413–439

```rust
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
```

A screenshot copies the internal target. Each row occupies 1280 times four bytes, or 5120. That is twenty groups of 256 bytes, so no extra row padding is needed. The CPU waits to read this copy. Ordinary frames skip this branch. The screenshots show the composed logical image. They cannot establish the margins around the final desktop window.

## Count what crosses the API

`design/live_cost.rs` lines 17–38

```rust
for trial in 0..105 {
    let mut g = Game::default();
    let timer = Instant::now();
    for frame in 0..230 {
        match frame {
            25 => {g.action(Start,true); g.action(Right,true);}
            57 => {g.action(Right,false); g.action(Bike,true);}
            142 => g.action(Night,true),
            _ => {}
        }
        g.step();
        g.step();
        black_box(&g.sounds);
        g.sounds.clear();
        let pose = black_box(g.frame());
        ui.build(&g,false);
        let vertices = black_box(ui.vertices.as_slice());
        assert_eq!(size_of_val(&pose),304);
        assert!(vertices.len()<=4096);
        if trial==0 {
            println!("{frame},{:.5},{:.5},{:.5},{:.5},{},{}",g.ball.x,g.ball.y,g.height,g.goal,vertices.len(),size_of_val(&pose)+size_of_val(vertices));
        }
```

The exercise simulates two ticks for each synthetic redraw. It drains cues without playing them and builds the keyboard HUD. The black box calls discourage the optimizer from deleting unused work. The program checks the pose size and the vertex capacity on every iteration.

| Redraw | Observation | Ball height | HUD vertices | Total bytes |
|---:|---|---:|---:|---:|
| 20 | [Street](../media/native-menu.png) | 0.22000 | 678 | 13,864 |
| 55 | [Dribble](../media/native-run.png) | 0.22896 | 936 | 19,024 |
| 86 | [Kick](../media/native-flip.png) | 2.34902 | 936 | 19,024 |
| 120 | First goal countdown at 2.5 | 0.22000 | 1,488 | 30,064 |
| 125 | [Celebration](../media/native-goal.png) | 0.22000 | 1,488 | 30,064 |
| 213 | [Night](../media/native-night.png) | 0.22000 | 1,470 | 29,704 |

`native/src/render.rs` lines 351–355

```rust
let mut encoder = d.create_command_encoder(&Default::default());
let scene = &self.scenes[usize::from(g.menu)];
q.write_buffer(&self.params, 0, bytemuck::cast_slice(&g.frame()));
self.hud.build(g, pad);
q.write_buffer(&self.vertices, 0, bytemuck::cast_slice(&self.hud.vertices));
```

Multiply 936 vertices by twenty bytes and add 304 for the pose. That yields 19,024 bytes. The moving kick has the same byte count as the dribble. Pose values changed while the number of overlay triangles stayed constant. At the goal, 552 extra vertices add 11,040 bytes.

Across all 230 redraws the two writes would carry 5,645,960 bytes. The poses account for 69,920. The remaining 5,576,040 belong to the HUD, about 98.76 percent. Peak usage in this run reaches 1,488 of 4,096 available vertices. A different menu or longer text could exceed that observed peak.

These are logical write sizes for successfully acquired frames. Driver copies, alignment, texture reads, startup uploads and display traffic are outside the count. Shared memory does not remove the need to synchronize access.

```mermaid
flowchart TD
  A[Prepare atlas once] --> B[Reset game]
  B --> C[Start timer]
  C --> D[230 redraws]
  D --> E[Stop timer and check score]
  E --> F{105 batches complete?}
  F -->|no| B
  F -->|yes| G[Keep last 100 and sort]
  G --> H[Report ranks 50 and 95]
```

`design/live_cost.rs` lines 39–46

```rust
}
        let elapsed=timer.elapsed().as_nanos();
        assert_eq!(g.score,[1,0]);
        if trial>=5 {samples.push(elapsed);}
    }
    samples.sort_unstable();
    eprintln!("100 batches of 230 redraws. Batch mean microseconds per redraw at rank 50 = {:.3}, rank 95 = {:.3}",samples[49] as f64/230000.,samples[94] as f64/230000.);
}
```

The first batch writes the CSV and lies inside the five discarded warm-ups. Divide each measured batch duration in nanoseconds by 230 and then by 1,000. The saved run gave 3.955 microseconds at rank 50 and 7.677 at rank 95. These ranks describe batch averages. A single expensive redraw could hide inside a fast batch. Repeated timings will vary.

**Key insight.** Most changing bytes belong to the interface, while the most expensive measured graphics poses include extra background shading. Those facts answer different questions. Reducing HUD bytes cannot directly remove the background samples.

Try budgeting a new twelve-letter banner. Twelve visible quads add 72 vertices and 1,440 bytes. At the observed peak that gives 1,560 vertices. It fits. To establish a speedup from caching the banner, measure CPU packing and queue submission separately. The current exercise stops before submission.

Return to [the window and controls](41-native-port.md), [tick through the tackle](42-native-game.md) or [inspect the shader contract](43-native-gpu.md).
