# How the street, menu and match fit inside one artboard

Watch the middle child toss the ball. The hand moves up, the ball leaves it and the camera keeps following the group. A lantern slides behind the children. Meanwhile the words at the bottom of the screen hold their positions as the selection changes. That single picture contains several kinds of motion with different rules.

[The street study](04a-street.md) explains the models and the repeating road. Here we follow the connections between the moving parts. The recording tells us what reached the screen. The export tells us which instructions and data were available. The sibling `rive-runtime` checkout shows what happens when a script calls those instructions. Only a running trace could give us the exact calls for a particular picture.

## Find the boundary between the menu and the match

The supplied MP4 has 1,650 frames at 60 frames per second. Count from zero. Frame 179 at 2.983 seconds shows Online highlighted. Frame 180 at 3.000 seconds shows the field and a scoreboard. To inspect the boundary without changing the source, run this command from the project directory.

```sh
ffmpeg -v error -i *.mp4 \
  -vf 'select=between(n\,176\,180),scale=256:-2,tile=5x1' \
  -frames:v 1 -vcodec mjpeg -f image2pipe - | ffplay -
```

The cut establishes the sequence in this recording. It leaves out any intervening inputs, matchmaking or loading. In particular, selecting Online and completing an online session are different claims. The highlight shows a visual selection. Keyboard focus and network state need separate evidence.

Now look at `build/inventory.txt` lines 131–149, 208, 225 and 265. The main artboard is Bicycle Kicks. A component named Match viewport contains a scripted layout. That layout receives three further artboards as inputs.

| Input | Artboard | What the records provide |
|---|---|---|
| `menuRig` | Home modes | Five layout boxes and a direction change |
| `letterRig` | Impact poses | Translation and scale keys for a node called Letter |
| `passRig` | Pass pennant | Text animation for a passing cue |

There is no separate street artboard or match artboard in that list. In `offline/Player.as` lines 47–72, the local player obtains one game instance. Its two ongoing callbacks are short enough to read in full.

```as
    override advance(seconds: f64): bool {
        let g = this.game;
        if (g != null) g.advance(seconds);
        return true;
    }
    override draw(r: Renderer): void {
        let g = this.game;
        let board = this.board;
        if (board != null) this.fit(<f32>board.width, <f32>board.height);
        if (g == null || this.scale <= 0) return;
        r.save();
        r.transform(Mat2D.values(this.scale, 0, 0, this.scale, this.left, this.top));
        r.clipPath(this.screen);
        g.draw(r);
        r.restore();
    }
```

The first callback gives the game elapsed time. The second gives it a place to draw. The outer player has no instruction to unload a street file when the match starts. To explain a change in scenery, look inside the game.

## Inspect the game module without starting it

A WebAssembly import names a function the module expects its host to supply. A game can ask the runtime to update a GPU buffer, for example. An export gives the host a way to call back into the module. These two directions let the runtime drive a game that in turn requests drawing services.

At lines 129–130 of the inventory, `scripts_as` has 769,706 bytes of contents. The first byte is the outer content flag. The following 769,705 bytes form a WebAssembly module. This Node example reads its interface without creating an instance. The offset applies to this export only.

```js
const fs = require("node:fs");
const name = fs.readdirSync(".").find(p => /^81d175dc.*\.riv$/.test(p));
const bytes = fs.readFileSync(name);
const start = 9259422;
const game = new WebAssembly.Module(bytes.subarray(start, start + 769705));
const imports = WebAssembly.Module.imports(game);
const exportsList = WebAssembly.Module.exports(game);
console.log(imports.length, new Set(imports.map(i => i.module)).size,
            exportsList.length);
for (const group of ["rive_gpu_v1", "rive_artboard_v1", "rive_renderer_v1"]) {
  console.log(group, imports.filter(i => i.module === group).map(i => i.name));
}
```

The output gives 149 imports in 21 groups and 93 exports. The graphics processing unit (GPU) group alone has 38 imports. The following names come directly from that list.

| Group | Selected functions | Why they matter |
|---|---|---|
| `rive_blob_v1` | `asset_bytes`, `asset_read` | Read packed model data |
| `rive_artboard_v1` | `instance`, `animation_set_time`, `node_bounds` | Sample a layout and measure its children |
| `rive_gpu_v1` | `buffer_update`, `pass_draw_indexed`, `canvas_image` | Change frame data, submit geometry and expose the result |
| `rive_renderer_v1` | `draw_image`, `draw_path`, `modulate_opacity` | Combine images and vector drawing |
| `rive_data_v1` | `vmi_boolean`, `vmi_string`, `trigger_fire` | Read or change data associated with the lobby |

The exports include `host_obj_advance`, `host_obj_draw` and `host_obj_keyboard_event`. There are also generic transition callbacks. A compiled support library can expose callbacks that a particular scene never uses. The import list establishes which calls are available. It supplies neither the order nor their arguments.

```mermaid
flowchart TD
    P[Offline Player] --> A[Bicycle Kicks]
    A --> L[Scripted layout in Match viewport]
    A --> F[Café Corner and lobby focus]
    L --> H[Home modes layout]
    L --> R[Impact poses and Pass pennant]
    L --> W[Game WebAssembly module]
    W --> G[GPU services]
    W --> V[Vector drawing services]
    G --> I[Canvas exposed as an image]
    I --> V
    V --> O[Artboard drawing]
    F --> T[Nickname input]
    T --> O
```

## Keep the buttons fixed while the street moves

The Home modes artboard is 1,160 units wide and 76 high. Lines 208–224 of the inventory name the five options. They also identify a one-frame animation called Stack. Its only keyed property is 598 on object 1, the Mode flow style. The first key stores 2. The next key omits the value.

Two declarations explain that compact representation. See `include/rive/generated/layout/layout_component_style_base.hpp` line 91 and `include/rive/generated/animation/keyframe_uint_base.hpp` line 20.

```cpp
static const uint16_t flexDirectionValuePropertyKey = 598;
```

```cpp
uint32_t m_Value = 0;
```

Run `rive schema LayoutComponentStyle` and find `flexDirectionValue`. The CLI maps 2 to row and 0 to column. In `src/layout/layout_component_style.cpp` lines 229–232 the runtime passes the numeric direction to Yoga, the layout engine.

```cpp
YGFlexDirection LayoutComponentStyle::flexDirection()
{
  return YGFlexDirection(flexDirectionValue());
}
```

The module imports an operation to sample an animation at a chosen time. The bridge in `src/wasm/wasm_scripting_vm.cpp` lines 10361–10384 handles frame numbers, percentages and seconds. The following branch converts a frame number to elapsed time.

```cpp
if (mode == ArtboardWire::timeFrames)
{
  seconds = value / (float)host->animation->fps();
}
```

At 60 frames per second, choosing frame 1 requests 1/60 second. After applying that pose and updating layout, a script can ask where each box ended up. The node bounds call at lines 11421–11435 provides local or transformed coordinates.

```cpp
bounds = scriptedNodeBounds(
    component->localBounds(),
    world != 0 ? &component->worldTransform() : nullptr);
```

For example, center a 1,160 unit row inside a 1,280 unit artboard. It has a margin of 60 on each side. A local button center at x = 100 would sit at x = 160 after placement. The camera can move through the street without changing that calculation.

The structure supports a responsive menu and hit testing. The recorded row shows one arrangement. We cannot infer the width at which a script might switch to a column. Stack itself has no keys for the highlighting, the children's legs or the bicycle wheels. The lobby state machine at inventory lines 175–207 handles focus and editing. [The input chapter](08-input.md) follows that separate route.

## Give the children and the street the same camera

A uniform buffer is a block of values a shader can read during a draw. Compare three declarations in `build/names.txt`. Forward starts at line 79002, Optics at 99477 and Pitch at 102387. Each has the following fields in the same order.

```wgsl
eye: vec4<f32>,
projection: vec4<f32>,
frame: vec4<f32>,
impact: vec4<f32>,
angle: vec4<f32>,
light: vec4<f32>,
ball: vec4<f32>,
boots: array<vec4<f32>, 16>,
option: vec4<f32>,
```

One `vec4<f32>` holds four 32-bit numbers and occupies 16 bytes. Count seven vectors, sixteen boot vectors and one option vector. This common portion occupies 384 bytes. The fourth component of any vector sits twelve bytes after its start.

| Field | Byte position from block start | Example use |
|---|---:|---|
| `eye.xy` | 0 | Origin on the ground plane |
| `projection.x` | 16 | Horizontal projection scale |
| `frame.w` | 44 | Day and night lighting weight |
| `light.w` | 92 | Select walking or title branches |
| `ball.xyz` | 96 | Position of the ball |
| `boots[0]` | 112 | First of sixteen boot vectors |
| `option.x` | 368 | Horizontal correction in the title projection |

Optics adds `spin`. Pitch adds `spin`, four marks, a footprint and contacts. Their full declarations therefore occupy 400 and 496 bytes respectively. Matching offsets allow one producer to prepare consistent values for several programs. They do not prove that every draw binds the same physical buffer.

> **Key insight.** The walkers and buildings can share a camera while their geometry comes from different assets. The menu can use a separate 2D layout. Keeping the camera values consistent across draws makes the picture read as one place.

Forward projects a posed character at lines 79107–79113. The horizontal offset uses the camera's two ground coordinates. The result also depends on the character's height.

```wgsl
let dx = dot((p.xz - eye.xy), a_2.xy);
let dz = dot((p.xz - eye.xy), vec2<f32>(-(a_2.y), a_2.x));
let up = ((eye.w * p.y) - (eye.z * dz));
let d_2 = ((lens.z - (eye.w * dz)) - (eye.z * p.y));
```

Pitch uses nearly the same calculation at lines 102490–102493. Its function accepts the offset already formed. Both projections return depth as the fourth coordinate at lines 79138 and 102518. The GPU divides the horizontal coordinate by that depth.

Take a level camera with no roll and horizontal scale one. Move it one unit sideways in a 1,280 pixel picture. A stationary object at depth 8 shifts by 640 divided by 8, or 80 pixels. A wall at depth 32 shifts by 20. A child who travels sideways with the camera barely shifts. That difference is parallax. No individual scrolling speed for the lantern is needed in this example.

## Coordinate a backpack, a wheel and a tossed ball

A backpack must follow the body. A wheel rotates around its hub while travelling with the bicycle. A ball has to leave a hand and come back. Each prop needs a different relationship to the character.

The Forward program reads `camera.light.w` at lines 79284–79285. Pitch makes the same comparison at lines 102620–102621.

```wgsl
let _e19 = camera.light.w;
let walk = (_e19 < -2.5f);
```

As [the model analysis](04a-street.md) shows, the walk branch allows the bag to continue through the pose logic. Other poses can use `droppedBag`. The bicycle gets a separate transform with a wheel rotation. That arrangement allows a bicycle to appear beside a goal without requiring a walking child beside it. The exact draw choice at the goal remains unobserved.

Pitch has a separate way to position a ball. At lines 102702–102706 it scales a model vertex by the ball axes, then adds a supplied center.

```wgsl
if (kind_1 == 16u) {
    let _e146 = camera.ball;
    let _e148 = ballAxes();
    p_2 = (_e146.xyz + (vertex_1 * _e148));
}
```

An ordinary radius of 0.12 and a center at height 1.50 put the top vertex at 1.62. A script can move that center separately from the hand joints. A test implementation could follow the palm until release, follow an arc during flight, then meet the returning palm. There is no gravity or release time in this vertex expression. Recovering the actual toss requires a sequence of center and joint values.

## Change the light without changing the walk

Forward reads `camera.frame.w` into `moon_5` at line 82058. Pitch reads it into `moon_4` at 104812. The model shader selects a lighting routine for walking at lines 82370–82375.

```wgsl
let _e710 = camera.light.w;
if (_e710 < -2.5f) {
    let _e713 = tone;
    let _e714 = walkLight(_e713, p_11, q_11, n_6, view_1, k_7, moon_5);
    color = _e714;
}
```

The character and environment also agree on a sun direction of (−1.56, 1, −0.88) at lines 79040 and 102408. Pitch has two park texture bindings. Its sampling helper takes shortcuts at exactly zero and one. For intermediate weights it reads both at lines 103975–103977.

```wgsl
let _e27 = textureSampleLevel(parkDay, parkSampler, pt_2, 0f);
let _e32 = textureSampleLevel(parkNight, parkSampler, pt_2, 0f);
return mix(_e27.xyz, _e32.xyz, night_3);
```

At 0.25 the sample contains three quarters day and one quarter night. The existence of this operation does not establish that the game fades between the two in real time. The recording cuts between lighting conditions. The separate fields do give us a useful experiment. Hold the walking selector constant and vary only the lighting weight.

## Trace the last step into the picture

The mode field also distinguishes the title treatment. At lines 82112–82113 the equality test uses exactly −2.

```wgsl
let _e112 = camera.light.w;
let title_1 = (_e112 == -2f);
```

A value below −2.5 selects walking. Exactly −2 selects title shading. A value of zero selects neither of those branches. This leaves many other possible conditions. Treat these numbers as selectors in particular shaders. A smooth interpolation from −3 to zero could briefly enter unwanted branches or miss an equality test entirely.

The following diagram gives one possible submission order consistent with the imported functions. It illustrates the handoff between systems. We have no record of the actual number or order of passes.

```mermaid
sequenceDiagram
    participant H as Host
    participant G as Game
    participant U as GPU services
    participant R as Rive renderer
    H->>G: Advance elapsed seconds
    G->>G: Update pose, ball, camera and menu state
    H->>G: Draw
    G->>U: Supply frame and joint data
    G->>U: Draw environment and models
    G->>U: Finish passes
    G->>U: Request canvas image
    U-->>G: Image handle
    G->>R: Draw image and interface
    R-->>H: Artboard contents
```

Follow the C++ bridge in `src/wasm/wasm_scripting_vm.cpp`. Lines 5130–5148 check a buffer update before copying. An update that exceeds the allocated range can return early. A stale camera in only one program could make feet slide across the pavement.

```cpp
if (host == nullptr || host->immutable || dataCount == 0 ||
    uint64_t(dstOffset) + dataCount > host->buffer->size())
{
  return;
}
```

An indexed draw at lines 4759–4792 carries an index count, instance count, first index, base vertex and first instance. Those arguments can select one model range or repeat a district. At lines 5010–5013 an open pass can finish.

```cpp
if (host->pass != nullptr && !host->pass->isFinished())
{
  host->pass->finish();
}
```

A canvas image can enter the ordinary Rive drawing system. Lines 3770–3789 mint an image handle and retain a reference to the backing canvas.

```cpp
return vm->handles().mint(
    WasmScriptingVM::HandleTable::Tag::image,
    new HostImage{
        ref_rcp(static_cast<RenderImage*>(host->canvas->renderImage())),
        host->canvas});
```

The renderer checks the image and sampler at lines 7825–7838. It also warns if the canvas frame is still open. This interface lets graphics generated by GPU passes share an artboard with text, paths and the nickname field.

## What to measure during a real transition

Start a capture while the selection changes. Record the game instance, canvas handle, frame number and bound buffer range for each draw. Read offsets relative to that binding. Compare bytes 44 and 92 across the environment and player programs. Track the ball center at 96 against the hand motion. Record the first moment when the town index ranges disappear and the field ranges take over.

If a new canvas appears, check whether the old one is still drawn with decreasing opacity. If one canvas persists, check for changed draw ranges, camera values or an overlay pass. A video cut cannot choose between those explanations. These measurements would establish which parts persist across the switch.

Continue to [the local rebuild](05-rebuild.md) to compare its explicit scene choices with the evidence above. [The resource chapter](10-resources.md) explains why the lifetime of a canvas can differ from the lifetime of the game file.

## Distinguish a cut from a load

Frames 179 and 180 bound the visible switch to one display interval, about 16.7 milliseconds. They place no lower bound on when preparation began. A host could construct the pitch during the walk, or it could prepare the first visible pitch frame at the switch. Both can produce those two pictures. To distinguish them, log the first pitch resource allocation, the selection event and the first draw using that resource against the same clock. An allocation early in the walk rules out creating that resource entirely on selection. It still tells us nothing about when the first match rule ran. Record that separately.
