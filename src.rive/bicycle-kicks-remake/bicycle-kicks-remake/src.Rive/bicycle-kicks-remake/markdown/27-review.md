# Check a claim against the engine

A reader should be able to discover when an explanation stops being true. Try this claim from [the first pass](00a-one-pass.md). A defender gets to intercept before the receiver gets the ball. Look for two decisions in [the simulation](21-simulation.md). Is the interception check allowed? If it succeeds, does control return before the receiver's turn?

```mermaid
flowchart TD
    A[Free ball after the movement update] --> B[Compute flight position and height]
    B --> C{Eligible opponent in range outside practice?}
    C -->|Yes| D[Give opponent the ball and return]
    C -->|No| E{Flight finished?}
    E -->|No| F[Leave ball in flight]
    E -->|Yes| G{Receiver number above zero?}
    G -->|Yes| H[Give receiver the ball]
    G -->|No| I[Score and start celebration]
```

The loop visits players in ascending order and exits on the first eligible interception. Height and horizontal distance must both be strictly below the limits. A defender exactly 0.67 units from the center fails the outfield distance test. A keeper at that same distance passes the distance test, with height still to check. An automatic catch can occur at the end of a pass even if the receiver is not exactly at the ball. A port that waits for a collision with the receiver changes the rule.

## Public operations of the editable game

The left column gives the exact function header. The second says what the caller must provide. The third explains the observable effect and common failure. The word any allows Luau to accept a value without a detailed type check. These operations still require a properly initialized game. A procedure with no explicit result changes state or draws.

| Match.luau | Input | Effect and edge case |
|---|---|---|
| `M.new():any` | No input | Returns a fresh user kickoff with a silent sound function. Park calls menu separately. |
| `M.reset(g:any, side:number)` | Existing match and side 1 or −1 | Rebuilds positions, ball and action flags. Preserves the score and clock. Does not reject other side numbers, so supply one of the two expected values. |
| `M.menu(g:any)` | Existing match | Starts the walk with Quick Match selected, empties the held keys and resets the street clock. Does not reset the lighting. |
| `M.press(g:any,x:number,y:number)` | Coordinates inside the design space | Tests lighting, menu, replay and action regions before computing a ground target. An active goal or windup blocks ordinary play. |
| `M.key(g:any,k:number,down:boolean)` | Key code and whether pressed | Updates held keys or dispatches actions. Releases matter for shooting. Park filters repeat events before this call. |
| `M.advance(g:any,dt:number)` | Finite elapsed seconds | Consumes intervals no larger than 1/60 second. Nonpositive time runs no steps. A long pause can require many iterations. |

| Field.luau and View.luau | Input | Effect and edge case |
|---|---|---|
| `F.fit(w:number,h:number):(number,number,number)` | Available width and height | Returns scale, left and top margins. Reject nonpositive scale before drawing. |
| `F.localPoint(w:number,h:number,p:Vector):Vector?` | Window size and position | Returns a design point or nil for a margin or nonpositive scale. The boundary itself is included. |
| `F.init(g:any,c:Context)` | Match and Rive resource context | Creates the target, depth image, pipelines, buffers and textures. A missing required blob, shader or image fails an assertion. |
| `F.pack(g:any,data:buffer)` | Match and writable storage of at least 304 bytes | Writes the match rows. In the street only rows 0 and 2 change. Never assume the untouched rows are clear after switching scenes. |
| `F.draw(g:any,r:Renderer)` | Match and active renderer | Returns early without a field or while waiting for image widths on a pipeline switch. Otherwise records draws and places the canvas image. |
| `draw(g:any,r:Renderer)` exported by View | Match and active renderer | Draws the world before the overlay. A missing font skips labels. The menu branch returns before match controls. |

Park.luau returns a function creating the node. It installs init, advance, draw, keyboardEvent, pointerDown, pointerMove, pointerUp and pointerExit. Up and exit share a handler that clears the drag. The separate host uses the [offline callback table](02-runtime.md). The two projects have different input owners.

## How to reproduce the checks

Use the game folder. The inventory requires the supplied file and sibling runtime. The source comparison also needs the browser and Rust checkouts, the Cargo sources and the printable shader text. See [the shader extraction](03-shaders.md) before running it.

```sh
mkdir -p build
python3 design/inventory.py 81*.riv > build/inventory.txt
LC_ALL=C strings -n 4 81*.riv > build/names.txt
python3 design/audit.py
python3 design/verify_hud.py
```

The [excerpt index](../media/excerpts.tsv) counts fenced examples in document order starting at one, including diagrams. It gives the first whitespace-normalized match for selected programming languages. In rows marked True the same fragment appears again. Use the chapter's own cited source for the intended context. Removing whitespace can hide a difference inside a string. A match cannot prove the surrounding explanation or the order of calls.

```sh
rive . --verify
rive inspect . --summary
rive . --test
rive offline --verify
rive inspect offline --summary
rive offline --test
```

The optional pass lesson adds a temporary twenty-first case. Its shell removes the copy afterward. The presentation test below reads the proposed shader in [the port chapter](20-port.md). Cargo needs the dependencies already installed for offline operation.

```sh
cargo test --offline --manifest-path design/shader-check/Cargo.toml --test presentation
python3 design/review_surface.py
```

After rebuilding this edition, run `python3 design/check_study.py` from the game directory to compare the printed records with a fresh inventory, verify all four sets of triangle indices and check the rendered code blocks and local links.

The second command uses Universal Ctags with JSON output to list declarations in the runtime and renderer include directories, browser source, browser bridge and the sibling wgpu application interface. The [declaration inventory](../media/declarations.tsv) and [command help](../media/cli.txt) are searchable offline. Each tab separates columns. Search for a qualified type and read its file and scope before treating two methods with the same name as equivalent. Ctags can include unrelated implementation details, miss generated symbols and report unknown access. The wgpu source used for the running example is the installed crate identified by Cargo.lock. The sibling repository is separate.

```mermaid
flowchart LR
    A[Find declaration] --> B[Check caller and inputs]
    B --> C[Follow success and failure paths]
    C --> D[Predict a result]
    D --> E[Run a controlled example]
    E --> F{Matches?}
    F -->|No| B
    F -->|Yes| G[Record what this example establishes]
```

**Key insight.** The final column in the declaration inventory means only that a word appears in a chapter. An empty column suggests a gap. A filled column still leaves the behavior to check. The source review covers the book's paths. Exhaustive explanations for all upstream public members and a blind first reading of every page remain open.

## Evidence from the supplied game and editable project

| Chapter | Reproduction | Limit |
|---|---|---|
| Guide and overview | Checked startup, mode choice, paired possession test, draw order and the five kinds of evidence. | The native scene film omits the Rive overlay. |
| 00a and 00b | Ran the pass in Luau. The packed midpoint is −2.4, 0.67, −2.5. Checked ordinary and lofted height curves, the movement guard and the swing timer. | The pencil projection holds the camera fixed. |
| 01 | Rebuilt the 307-object inventory and compared it with the earlier copy. Checked property skipping, the method flags, input targets and the two return transitions. | The flag mask describes callbacks, not a particular action. |
| 02 | Traced decode, child lifetime, focus, scale guards, draw and release in Player.as and the native bridge. | Live input forwarding needs a graphics-enabled host. |
| 03 | Checked the four shader records and entry points, skeleton addressing, lighting branches and signed depth example. | Available passes do not reveal actual submission order. |
| 04 | Sampled the supplied film at the listed times. Compared the PASS ranges and letter keys with the export. | A visible prompt is not a log of an input. |
| 04a | Ran the Python blocks in order. All five index pages cover their predicted intervals. Page 4 spans about 3.41 to 24.31 on z. | The unused 3,864 bytes have no confirmed purpose. |
| 04b | Compared frames 179 and 180 and inspected 149 imports across 21 groups and 93 exports. Checked shared camera offsets. | The recording cannot date resource creation. |
| 05 | Checked the converter, shared vertex storage, street and pitch instance counts and actual call direction from Park through View to Field. | Geometry conversion loses information. Preserve the source. |

The remaining tables record the individual chapter checks. Statements about a test left to a separate pass describe that chapter review. The combined run is summarized at the end.

## Browser host source review

| Chapter | Source check, omission and correction | Evidence boundary |
|---|---|---|
| 06 | runtimeLoader.ts 266–276, 344–542 and webgpu_renderer.js 155–174 separate adapter selection, device creation and download retries. Added fallback and missing-script branches. Corrected the owner checks and lane wait in rive_script_runner.mjs 2384–2412. Checked file.cpp 1859–1937 for script admission and three start results. | The file size and module record are local evidence. No deployed package, adapter or network trace was available. |
| 06a | rive.ts 2589–2604, 3798–3892 and 4690–4705 explain reference count, reload and renderer mismatch. Added an example of two claims and distinguished a simulated reference from a real reload. | Node observed one start and two rejections, then claim, release, reimport false, discard. The scripts substitute the loader and renderer. |
| 07 | rive.ts 4226–4238 and 4395–4589 distinguish controller change, elapsed time, drawing and settling. Corrected the canvas restore order in bindings_webgpu.cpp 1233–1259. Checked five stabilization passes in state_machine_instance.cpp 7208–7254. | The clock calculation is a worked example. The inline diagram assumes no intermediate encoder submission. No display timing measured. |
| 08 | registerKeyboardInteractions.ts 344–454 and focus_manager.cpp 1392–1453 show browser gates, capture and bubbling. Added Tab, overlay and absent-focus branches. Added direction checks from data_bind_container.cpp 296–321. Verified the Lobby paths, flags and transitions against a fresh inventory and queried five Rive schema types. | Inventory matched build/inventory.txt byte for byte. Binding records do not reveal pass selection logic. |
| 08a | rive.ts 4243–4388, 6003–6057 and 6478–6488 distinguish per-machine reports from post-loop callbacks. Corrected the ordering diagram and documented reference acquisition before release and the null guard. | Node observed three wakes, one Sam notification and final Ali. The null probe recorded wake, set, bind, wake. Native propagation was simulated. |
| 08b | rive.ts 4285–4357 routes accessible actions to the first active machine. Added that constraint, version 2 byte arithmetic and the missed-pose retry order from xr_driver.ts 340–361 and 490–501. | Node observed 16 bytes, copied 0.75 and reused −0.25. Simulated support returned null, vr, room. No hardware or screen reader validation. |

## Source review of chapters 09 through 10b

| Chapter | Evidence and corrections | Limit |
|---|---|---|
| 09 | Inventory 146–149 and 208–308, names 119129, generated animation and layout headers, animation, text and scripting sources. Checked all four Relay ranges and frame 11 math. Added Stack defaults, search indices and the remap application and mix gates. | A module name cannot establish the actual script call sequence. |
| 10 | Inventory 3–24 and 121–128. Read the four bundle headers, 52 descriptors and 12 metadata sections from the export. Measured Park at 2172 by 724. Checked importer, asset, scripting, web loader, WebGPU image and cleanup sources. Added admission, partial reads, device refusal, retry and worker distinctions. | No live network, device replacement or shared-player teardown test. |
| 10a | Bone, skin, tendon, weight, inverse kinematics, vertex and mesh sources. Checked both knee solutions, slot arithmetic, missing links and index checks. Compared names 79418–79420. Split mesh data from curve inputs in the diagram. | The exported game has no ordinary Bone, Skin or Mesh records. The paper leg is an exercise. |
| 10b | Inventory 25–40 and 225–264, key sampling, listener, report, audio, trim, feather and depth-stencil shader sources. Checked the position and scale table, trim lengths and color arithmetic. Added whole-frame sampling, last-key hold, invalid report and sound paths. | Neither contact timing nor actual cue playback follows from asset names. Color values omit dithering. |

## Grandfather review of the vector and composition chapters

| Chapter | Source and evidence | Correction and remaining limit |
| --- | --- | --- |
| 11 | View.luau 57–104, render_context.cpp 489–554, atomic_draw.glsl 826–856. Fill 0.75, stroke 0.5, incorrect fill 0.5. | Separated camera movement from world movement and artboard scaling. Diagram now accounts for the street return. Model omits simultaneous updates and identifier exhaustion. |
| 12 | draw.cpp 890–902 and 1064–1125, rive_render_path.cpp 202–243. Midpoint errors 0.198, 0.793 and 0.228 pixels. | Added the clip exception and missing-triangulator fan branch. Midpoint tests cannot establish a bound between samples. |
| 13 | rive_renderer.cpp 1106–1155 and render_context.cpp 750–812, 1890–1916 and 4700–4740. | Distinguished clip collection failure from paint reclamation. Added the 108 versus 100 retry failure. Group and barrier counts for the actual match remain unmeasured. |
| 13a | render_context.cpp 489–554, Vulkan implementation 1215–1325 and WebGPU implementation 2003–2008. Three buffers enable the atomic candidate. Two or an invalid query fall back in the exercise. | Added the four-sample default to the selector diagram and narrowed the destination read branch. No claim about the recorded device's selected route. |
| 13b | canvas_schedule.hpp 166–175 and 250–325, deferred_replayer.hpp 559–588, gpu_resource.cpp 35–94. Cycle test demotes the back edge. Early reuse test detects stars 81 80. | Distinguished host waiting from dependency ordering. Explained initial trail storage. No evidence that the recorded game ran a worker thread. |
| 14 | raw_text_input.cpp 171–231, View.luau 35–49 and 133–134, raw_text.cpp 576–599. Width exercise returned [36,80] and [28.53,72.53]. Accent examples counted 1 versus 2 code points. | Added line fitting, 64-step fallback and width adjustment in the flow. Actual glyph choice depends on font and shaping settings. |
| 15 | draw_raster_order_path.frag 107–127, layer_mask_compositor.cpp 125–166, deferred_replayer.hpp 786–795. Clip and opacity produced 0.4 and 0.16. Mask example produced 0.5 and 1.0. | Traced pipeline failure flag versus transient missing views and failed pass creation. Gray fixture cannot validate separate luminance weights. |

## Source review of chapters 16–20 and 26

| Chapter | Evidence and changes | Remaining limit |
|---|---|---|
| 16 | Checked the diagnostic at `design/shader-check/src/main.rs:3–303`, Field, both layouts and installed wgpu 30.0.2. Reproduced 129,603 street indices versus 129,604 after padding. Distinguished queue submission from device polling and clarified scene selection, clear colors and readback. | The offscreen run does not establish live window behavior. |
| 17 | Checked extraction, geometry, street and shader sources. Decoded 26,891 vertices and 7,189 attribute records. Checked indices and material consistency across all four mesh pairs. Recomputed vertex 19,150 as (−0.01811, 0.62629) before the shared transform. Corrected the joint diagram and clamp limits. | Slide estimates omit turns and leg extension. The remake has a simplified rig. |
| 18 | Counted 15,938 environment triangles by tag. Both paintings measure 2172 by 724. Recomputed the 128 and 188 color examples. Repaired shader citations for sampling, lighting and shadows. Traced depth and tag diagrams including generated tag 105. | Live color conversion and shadow performance require device measurements. |
| 19 | Checked camera and goal ordering in Match, Field, View and Stadium. Recomputed all six ball centers from the supplied bytes. Corrected pointer flow, marker placement and the countdown boundary. Recast unsupported older dimensions as hypothetical. | The camera phases hold scoring state. Interpolated replay remains a proposal. |
| 20 | Checked Park, Match, View, the installed surface and queue definitions and the sibling wgpu checkout at a3105e5bf. Distinguished surface acquisition from window notification. Added recovery paths, input boundaries, presentation vertex arithmetic and round-cap limitations. | The shader has a Naga test. A native window, hardware presentation and device loss were not exercised here. |
| 26 | Verified measurement logs, the 120-sample indices, nine fixture layouts and the 288-frame 24 Hz street video with FFprobe. The image test gave zero self-error and a maximum difference of 89 for the altered channel. Clarified the two capture paths and isolated environment variables. | The debug executable differs from the recorded hash. All other listed hashes matched. No equivalent hardware timing or paired live Rive image was available for this review. |

## Review of gameplay chapters

| Chapter | Evidence and corrections | Limits |
|---|---|---|
| 21 | Match.luau and Park.luau establish who holds the ball. Added a tabletop exercise, explicit zero check, practice and full-time exceptions. Exact duration 0.266580361 predicts tick 16. Rounding to 0.267 predicts tick 17. | The live test samples possession at 0.4 seconds. The tick is a calculation. |
| 22 | Followed keyboard dispatch and drag handling into Match.press. Removed duplicate fit code. Explained why held S differs from a button tap. The lab corrected two missed picks to match and practice. | Browser or native focus delivery still needs a live test. |
| 23 | Checked marker selection, strict ranges, recovery and motion. Explained the observation gap and timer rounding. Identical kickoffs produced owner 8 without S and 4 with S. | The comparison changes pursuit and capture range together. |
| 24 | Checked the camera decision before timer decrement, ankle correction and early return for the street. At 60 equal steps camera update 40 targets the scorer. Packed goal values were 0, 2.187 and 1.187. | Snapshots establish inputs. A stored slow-motion replay is a proposed extension. |
| 24a | Verified 47 supplied audio records, 17 scene assets, selection and scheduling branches. The saved capture reports perfect at 56 and net and goal at 62. ffprobe found 144 and 288 video frames at 24 fps and 48 kHz audio. | Offline mixes do not measure live device latency. The capture script was reviewed without overwriting either film. |
| 25 | Corrected geometry flow to include the initial draw before four samples. Highest indices were 23552, 26890, 41875 and 51333. Every artificial out-of-range index failed the comparison. Rive CLI 1.16.0 passed 20/20 remake and 2/2 offline tests. Root verify and inspect were clean. | No live Metal capture, benchmark, reader test or proof of complete gameplay equivalence. |

## Second review and reproducible investigations

| Chapter | What was checked | What to try |
|---|---|---|
| [28](28-browser-contracts.md) | All 85 explicit public names on the high-level Rive class and 50 RiveParameters fields in the selected revision. The event exercise used actual TypeScript methods with substitute dependencies. | Register a callback twice. Remove it once and predict the next dispatch. |
| [29](29-match-state.md) | The simulation uses 55 game fields across its lifecycle and 16 possible fields per player. Eight isolated tests checked restart and overlapping actions. | Hold the shoot key until the clock expires and release it. The release can start a new match. |
| [30](30-gpu-bridge.md) | All 38 graphics imports have compatible signatures. Verified native registration and browser wrappers. | Compare an unknown handle with a temporarily missing target. |
| [31](31-renderer-contracts.md) | Compared the public renderer with concrete backend choices. Checked 18 sampler combinations. | Trace a reversed path or an instance texture transform through the selected backend. |
| [32](32-artboard-instance.md) | Reviewed creation, fallback, lookup, binding and release against the native implementation and test fixtures. | Compare independent players with shared source geometry. Native fixture tests were read but not built. |
| [33](33-host-calls.md) | Compared all 149 game import signatures. Located the C, native and browser entries for all 519 operations. Tested the browser adapter with a controlled host. | Increase the output count from 1024 to 1025 floats. Watch the temporary allocation switch. |
| [34](34-stored-values.md) | Walked all 307 records, 633 stored fields, 368 generated type keys and 700 property keys. Compiled the actual SharedSidecar header in a lifetime test. | Change a shared radius twice. Only the first write needs a copy. |
| [35](35-runtime-core.md) | Traced sorting, invalidation, transforms and the cost of revisiting earlier work. | Predict the new position after moving a parent. |
| [36](36-runtime-state.md) | Checked candidate selection including the exact boundary at one quarter. | Change the comparison and predict the failing assertion. |
| [37](37-runtime-binding.md) | Compiled the direction checks for flags 10 and 11. | Distinguish primary direction from update order. |
| [38](38-runtime-layout.md) | Ran the native window search for ordinary, touching-edge, overlapping and empty lists. | Separate the size of a window from the size of its contents. |
| [39](39-runtime-queue.md) | Compared draw replacement and disconnect against queue and server code. | Predict which pending draws survive. |
| [40](40-native-lab.md) | Ran eager and deferred imports, two independent instances, a positive drawing control and a real trigger. | Calculate a position between keys and explain zero paths. |

Rebuild [the offline reference](../media/atlas/index.html) with the following commands. Use the checkout versions in the study record, Universal Ctags with JSON support, Node, Python 3 and the installed Cargo source for wgpu 30.0.2. The index includes selected source trees and their private helpers. It excludes unrelated examples, third-party dependencies, binary assets and the supplied game's executable bytes. Keep this local to your study.

```sh
python3 design/build_atlas.py
python3 design/inventory.py 81*.riv --map > build/inventory.txt
node design/test_atlas.cjs
node design/check_bridge.mjs
rive design/review-match --test
```

The reference has a source lookup for each generated property and binding. The test uses a small substitute for the document interface to exercise selection, switching scope and loading data from disk. It checks the target lines for all host entries. It does not check visual layout. Names in source search may include declarations from mutually exclusive builds.

## Combined verification

The ordinary suites passed 20 editable cases and two host cases. The separate pass exercise passed with all 20 other cases. Naga accepted the two presentation shader entry points. The [new software run](../media/review-measurement.txt) used the rebuilt executable with 120 synchronized frames. It reported a middle sample of 55.05 milliseconds and a 95th percentile of 81.92 milliseconds. Decoding both the resulting image and the saved cut to four bytes per pixel gave 3,686,400 identical bytes. These are two outputs of the independent renderer. The [Metal comparison](26-measure.md) also ran on matching inputs. The two images differ slightly. A second trial aligned the vertex and fragment timers on nine poses. Five poses exceeded the ten percent margin and four were inconclusive. The [108 paired measurements](../media/gpu-pairs.csv) can be recalculated from [the recorded samples](../media/gpu-trials.json).

## How to check a native claim

Open the [file map](../media/runtime-files.tsv) in a spreadsheet. Filter for artboard.cpp and compare the listed line intervals with the claim. A blank row of evidence means the matching pass did not choose an excerpt in that file. A question mark marks more than one occurrence of the same code. In the [function map](../media/runtime-functions.tsv), filter by scope and access to include private and protected helpers. The two final columns answer different questions. Does an excerpt include the declaration's first line? Does a chapter use its name outside a fenced block? Neither column proves that a reader understands it. A declaration and a definition can each appear, and an out-of-class definition may have no access label.

A separate reader worked through the boundary choice, the binding flag change and the missing apply call from the prose. That review exposed an ambiguous direction label, a missing initial position and a misleading arrow from the control drawing. All three are corrected. The review used another technical agent. It did not include a child or first-time human reader.

### What failed in a small build

[Read the minimal build results](../media/native-minimal.xml). Search for success="false". In bounds_test.cpp the background should widen when the text becomes longer. The expected widths are about 42 and 138 units. This build returned about 10 both times. In the second case the left layout cell should extend to 88 by 84. Both measured edges were zero. The object lookup assertions passed. Finding an object and computing its geometry require different capabilities. With text shaping and layout disabled, these cases fail. Keep both failures visible when comparing a build with those features enabled.

### Repeat with the features enabled

The minimal run passed 174 of 176 selected cases. The enabled build uses HarfBuzz for glyph shaping, SheenBidi for the order of mixed writing directions and Yoga to compute layout. Now the same two cases pass. Compare the [second report](../media/native-results.xml) with the first by file, test name and line. All 176 cases passed, covering 1,119,364 assertions. Repeated assertions inside loops account for much of that count. Enabling both features together does not isolate how much each one contributed.

The test build defines TESTING for all compilation units. A temporary copy of layer_mask.hpp guards accessors for disabled canvas fields. The minimal build also needed a guard around text accessors. The sibling checkout and the test expectations are unchanged. The driver selects tests that link without a full renderer, generated shaders or editor APIs. The native import experiments use the original headers.

The [runtime file map](../media/runtime-files.tsv) lists 2,033 files in src and include with the selected C++ extensions. The [function map](../media/runtime-functions.tsv) includes 964 rows tagged private and 887 tagged protected. For a concrete reading test, follow the private helper from a caller through its early return to the effect on the next frame. A name hit alone cannot answer that question.
