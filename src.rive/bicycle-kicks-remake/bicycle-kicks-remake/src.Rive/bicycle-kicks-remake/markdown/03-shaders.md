# How four shader bundles draw the park, players and camera effects

The game stores separate programs for characters, scenery, image effects and a device display. These programs show how a shoe can bend grass and how a ball can stretch a net. They also show why the game can change the light while the camera moves.

Read [the architecture](01-architecture.md) for file structure and [the runtime](02-runtime.md) for graphics commands. Use [the scenes](04-scenes.md) to compare the program logic with the supplied recording.

## Identify the programs before inferring a frame

A shader is a program for the graphics processing unit. A vertex shader places points in a scene. A fragment shader computes the result at a sample of a visible surface. A pipeline connects the programs to resources. An entry point is the function that the pipeline selects.

Read a shader expression like a short instruction. A vector is an ordered group of numbers. In `vec3<f32>` the 3 counts components and f32 means a floating point number stored in 32 bits. The letters x, y, z and w select the first through fourth entries when present. The fourth entry can hold a switch or weight. Its meaning depends on the program. A suffix such as 0f marks a floating point value. A pair of equals signs tests equality. A function named clamp keeps a number inside two limits. Clamping 1.2 to the interval from zero to one gives one. In this shading language `select(a, b, condition)` chooses b when the condition is true and a otherwise.

The table uses the original file byte offsets from `build/inventory.txt:121–128`. Sizes include the content envelope. The runtime reads that envelope at `../rive-runtime/src/assets/shader_asset.cpp:11–40`. The index at lines 110–130 begins with a header that identifies the version and counts the variants and sections.

| Shader asset | Record offset | Content bytes | Vertex entry points | Fragment entry points |
|---|---:|---:|---|---|
| Forward | 7,045,694 | 1,054,750 | player, edge, shadowDepth | line, paint |
| Optics | 8,100,464 | 153,979 | screen | prefilter, capture, highlights, diffuse, focusPlane, viewfinder, aperture, background, litBackground, portrait, foreground |
| Pitch | 8,254,462 | 769,437 | arena, district, meadowVertex, townDepth | meadowShade, shade |
| Viewfinder | 9,023,917 | 235,389 | device, edge | line, paint |

The following commands recreate the line references used below. Run them from the project root with the supplied game. The `strings` utility reads printable sequences. This operation reads the file without executing the game.

```sh
mkdir -p build
python3 design/inventory.py 81*.riv > build/inventory.txt
LC_ALL=C strings -n 4 81*.riv > build/names.txt
grep -A1 -E '^@(vertex|fragment)' build/names.txt
```

The local output contained 124,832 lines. Other versions of `strings` can give different line numbers. Search for the function declarations if that happens. The examples below quote short, contiguous fragments of WebGPU Shading Language from `build/names.txt`. The four-character filter removes short lines, including closing braces. The fragments are evidence for the analysis. They do not form a compilable source file.

**Key insight.** Entry point names are local to a shader bundle. Both `Forward` and `Viewfinder` have a function called `paint`. One takes a `Lit` value. The other takes a `Surface`. A search for the function name alone can put a device screen in the player shader.

## Forward gives the body and shadow the same pose

Each character starts with packed geometry. The vertex inputs at lines 79021–79026 define five attributes. In the shader, `f32` is a 32-bit floating-point value and `u32` is a 32-bit unsigned integer. A vector holds several numbers of one type.

```wgsl
@location(0) position: vec3<f32>,
@location(1) normal: vec3<f32>,
@location(2) weights: vec3<f32>,
@location(3) id: u32,
@location(4) fields: u32,
```

The position locates the vertex. The normal indicates the surface direction. Weights help combine transforms. The identifier selects a player. At lines 79101–79102, `expandVertex` unpacks `fields`. The low eight bits enter the fourth position component. The next eight enter the fourth normal component. The upper sixteen supply the first weight component.

For example, the value 197121 has the hexadecimal form `0x00030201`. The resulting fields are 1, 2 and 3. This example demonstrates the bit layout. It makes no claim about a specific vertex in the recording.

At lines 79012–79020 the structure `Skeletons` includes the following arrays.

```wgsl
joint: array<mat4x4<f32>, 120>,
lineup: vec4<f32>,
idleWind: array<vec4<f32>, 2>,
sleeves: array<vec4<f32>, 4>,
fabric: array<vec4<f32>, 16>,
hair: array<vec4<f32>, 8>,
```

Two further vectors are named `bike` and `rolling`. These names alone do not specify a kick command. A four-by-four matrix can represent a change in position and orientation. The 120 matrices contain 7,680 bytes of scalar data. At lines 79418–79420, `pose` selects two entries.

```wgsl
let base_1 = (id_9 * 15u);
let a_3 = rig.joint[(base_1 + u32(v_7.position.w))];
let b = rig.joint[(base_1 + u32(v_7.weights.x))];
```

For player index 5, the base is 75. The example packed fields above select entries 76 and 78. Eight groups of 15 fit into the array. The last group starts at 105. Lines 79467 and 79498–79507 read play, motion and articulation data from slot 14 of a group. Counting all 15 entries as independent bones would overstate the evidence.

The following diagram shows data dependencies in lines 81772–81796 and 82007–82017. Each entry point invokes the shared functions for itself. The diagram makes no claim about when the host submits each draw.

```mermaid
flowchart LR
    V["Packed vertex"] --> E["expandVertex"]
    E --> P["pose"]
    R["Skeletons joint data"] --> P
    P --> B["player returns Lit"]
    P --> O["edge offsets the surface"]
    P --> S["shadowDepth takes world position"]
    S --> A["atlas coordinates"]
```

The player entry returns the posed vertex directly at lines 81773–81776.

```wgsl
fn player(v: PackedVertex) -> Lit {
    let _e1 = expandVertex(v);
    let _e2 = pose(_e1);
    return _e2;
```

The edge path also uses the posed surface. It computes a distance term, a lighting term and a varying pressure in lines 81800–81807. Lines 81930–81935 project an offset point and adjust depth. This provides a geometry-based outline that can vary across one body.

For the shadow, lines 82008–82011 take the same world position.

```wgsl
fn shadowDepth(v_2: PackedVertex) -> @builtin(position) vec4<f32> {
    let _e1 = expandVertex(v_2);
    let _e2 = pose(_e1);
    let pos_1 = _e2.world;
```

Lines 82012–82017 select a light direction and project the result into an atlas. An atlas holds several regions in one texture. The character can change its pose once in the input data. Both the visible body and its shadow use that change.

## Pitch combines scene geometry with local reactions

The pitch program accepts different geometry formats. Lines 104303–104309 send attribute value 17 to `strand` and send other values to `projectWorld`. Lines 104311–104315 use a separate path for district geometry. The fourth colour component carries a tag.

```wgsl
let tag = round((c.w * 255f));
let kind_2 = select(tag, 20f, (tag >= 100f));
```

The shader uses the original tag and the selected kind when it calls `projectWorld`. For a tag of 112, the kind becomes 20. For 17, the kind remains 17. Here the fourth colour component can carry a material code instead of opacity.

The camera structure at lines 102387–102400 contains position, projection, frame, impact, angle, light and ball vectors. It also has 16 boot vectors, options, spin, marks, footprint and contact data. The related structure in `Forward` ends earlier at line 79011. Check each declared layout before assuming two programs use identical buffers.

### A foot changes the grass at the vertex stage

The function `meadowVertex` starts at line 104317. Lines 104488–104500 choose the ball or a boot as a contact point. The shader measures the horizontal distance from the grass root to this point.

```wgsl
let v_7 = (_e444.xz - _e446.xy);
let d_13 = dot(v_7, v_7);
```

The dot product gives squared distance. A horizontal offset of 0.3 and 0.4 gives 0.25. This passes the first comparison against 0.29 at line 104501. A point 0.6 units away gives 0.36 and fails. The later checks require a height below 0.29 and above −1. Passing these tests permits a push calculation. Its strength can still be zero.

Lines 104518–104523 keep only a stronger push. Two feet near one blade need not cause twice the deflection.

```wgsl
if (push > _e485) {
    press = (v_7 * push);
    weight = push;
}
```

### The net has a special close-up calculation

At lines 102715–102733, one branch checks the side of the impact and a value in `camera.light.w`. Earlier conditions also apply. In this branch, the value −1.25 selects the following operation.

```wgsl
let _e182 = replayNet(_e180.zy);
p_2 = (_e179 + _e182);
```

The alternative calls `bulge` and changes the horizontal coordinate. Lines 102556–102569 show why the replay version can look different. It measures distance from the impact with different scales on the two axes. A factor named `pin_1` reduces displacement near the frame. The wave depends on distance and elapsed impact time.

```wgsl
let wake_1 = max(0f, ((_e29 * 60f) - (5.8f * r_2)));
```

At distance 1 and time input 0.05, the result is zero. At input 0.2, it is 6.2. A damped sine uses this value to move the disturbance outward. The expression does not establish a fixed simulation rate of 60 frames per second.

### Day and night use separate samples

The `pigment` function at lines 103964–103977 reads `camera.frame.w`. The code clamps the texture coordinates just inside each edge. At exactly zero it reads the day texture. At exactly one it reads the night texture. The other path samples both.

```wgsl
let _e27 = textureSampleLevel(parkDay, parkSampler, pt_2, 0f);
let _e32 = textureSampleLevel(parkNight, parkSampler, pt_2, 0f);
return mix(_e27.xyz, _e32.xyz, night_3);
```

A value of 0.25 gives 75 percent day and 25 percent night in the sampled colour space. The character shader also changes its shadow direction at lines 82014–82016. A screen tint alone cannot explain both operations.

```mermaid
flowchart TD
    T["camera.frame.w in pigment"] --> D{"Exactly zero?"}
    D -->|Yes| A["Sample parkDay"]
    D -->|No| N{"Exactly one?"}
    N -->|Yes| B["Sample parkNight"]
    N -->|No| C["Sample both textures"]
    C --> M["Mix by frame value"]
    A --> R["Return three colour components"]
    B --> R
    M --> R
```

## Optics uses depth to separate the subject from the background

The `Optics` program reads colour and depth as distinct inputs. Lines 99477–99497 declare a view structure, image layers, a sampler and `sceneDepth`. Lines 99525–99533 read one depth value and derive a separation value. The shader clamps the result to the range from zero to one.

```wgsl
let _e17 = view.spin.w;
let offset = (1f - ((0.5f * _e17) * (1f - depth)));
let _e29 = view.light.w;
return clamp(select(abs(offset), offset, (_e29 == -1.5f)), 0f, 1f);
```

For `view.spin.w` equal to 4 and depth equal to 0.25, the offset is −0.5. The normal absolute-value branch returns 0.5. The special −1.5 branch returns zero after clamping. This is a concrete example of a mode value changing the treatment of foreground depth.

At lines 99672–99678, `capture` combines reduced colour with the separation value in its fourth channel.

```wgsl
let _e16 = reduce(p_1);
let _e18 = separation(pixel_1);
return vec4<f32>(_e16.xyz, _e18);
```

Lines 99680–99690 average four highlight samples. Lines 99762–99778 calculate image coordinates at one quarter of each frame dimension. A 1280 × 720 input gives a 320 × 180 coordinate grid. That grid has one sixteenth of the input pixel count. Lines 99786–99803 examine four neighbours in one aperture branch. The shader uses their separation to adjust the sampling radius. The recording shows a sharp celebrating player against a soft background. Only a frame capture can confirm which of these entry points produced that shot.

## Viewfinder draws a device with its own display

The `Viewfinder` bundle has a separate pose structure at lines 115129–115138. It includes fit, turns, lean, display, motion, tape, 36 strip vectors, finger and keys. Lines 115603–115614 place the device geometry and its edge. The fragment function at lines 115674–115681 selects a special material for the display.

```wgsl
if (k_1 == 3i) {
    let _e17 = monitor(i_1.local, footprint_1);
    return vec4<f32>(_e17, 1f);
}
```

The monitor maps local coordinates to a grid at lines 115510–115528. It rounds the display size multiplied by 0.3. It also calculates `floor(age_1 * 30f)` to vary a line pattern over time. This value controls an effect in the shader. It does not measure the display refresh rate.

The bundle name and the `Optics` entry point named `viewfinder` are distinct. To prove a connection, capture the resource bindings for both draws. Check the texture written by the first pass and the texture read by the second. The static file alone cannot establish that connection.

Return to [the native execution path](02-runtime.md) or follow [the gameplay recording](04-scenes.md).

## Design a test that distinguishes the two optics modes

Use three samples at depths .25, .5 and .75. Keep spin.w at four. Predict which samples will change when light.w becomes −1.5. The values below model the separation term only.

```python
for depth in (.25, .5, .75):
    offset = 1 - 2 * (1 - depth)
    print(depth, min(1, abs(offset)), min(1, max(0, offset)))
```

Only the first sample changes, from .5 to zero. Taking an absolute value folds negative offsets onto positive ones. Clamping the signed value discards the negative side. A comparison using only the final two depths could falsely suggest the switch does nothing. Preserve the depth texture, camera and pose between captures so the comparison changes one cause at a time.
