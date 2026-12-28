# How the opening street keeps moving

In the recording, three children walk past a striped awning. One pushes a bicycle. Another tosses a ball. You can move the menu selection while the walk continues. How much of this scene could fit into a repeating picture?

![Six street frames show the moving ball, bicycle, shopfront and menu selection](../media/walk.jpg)

Read the frames left to right, then down. Follow the lantern behind the middle child. It moves right relative to the children. The ball rises above their heads and returns to hand height. The menu highlight moves from Quick Play to Local 2P. These observations come from the supplied recording, collected in `design/walk.jpg`.

[The scene guide](04-scenes.md) places this sequence in the game. Here we test what the supplied export can draw. The mesh data and shaders show how the street can repeat, curve and receive shadows. They cannot tell us the exact commands issued for each recorded frame.

## Find the town in the file

A vertex is a point with information attached to it. A triangle refers to three points by number. Each number is an index. Indexing lets neighboring triangles use the same corner. The town keeps coordinates, appearance and indices in separate arrays.

Use [the shader chapter](03-shaders.md) to produce `build/inventory.txt` and `build/names.txt`. All shader line references below refer to the latter file. The printable text omits short lines such as closing braces. The excerpts show the embedded WebGPU Shading Language programs.

## Read the packing marks

In Python the less-than sign inside a format string means the lowest place comes first. A pair of bytes 2 then 1 in this order represents 2 + 1 × 256 = 258. B asks for one unsigned byte, H for two and I for four. Unsigned means the value cannot be negative. The letter f asks for a four-byte floating point value. A digit before a letter repeats it. So HH4B consumes two pairs of bytes and four single bytes. A colon inside square brackets starts a slice that stops just before its upper endpoint. This lets the next section start exactly where the previous one stopped.

An assertion is a test that stops the exercise if a prediction fails. A failed table length suggests a wrong starting address or record size. Correct lengths with out-of-range keys suggest a different field order or byte order. Check these before blaming a shader for scrambled colors.

## Decode the position and appearance tables

Run these Python blocks in order from the project root in one interpreter. The offsets select payload bytes in the supplied export. They skip the record headers. The checks compare those bytes with the local extractions when present.

```python
from pathlib import Path
from struct import unpack_from, iter_unpack
from hashlib import sha256

path = next(Path(".").glob("81d175dc*.riv"))
raw = path.read_bytes()
assert sha256(raw).hexdigest() == path.stem

def payload(name, start, size):
    block = raw[start:start+size]
    saved = Path("build") / (name + ".bin")
    assert len(block) == size
    if saved.exists():
        assert block == saved.read_bytes()
    return block

town = payload("Town", 3388200, 2293674)
faces = payload("TownFaces", 5681896, 697964)
near = payload("TownNear", 6379881, 79764)
forward = payload("Forward", 1312032, 814198)
triangles = payload("Triangles", 2126252, 283480)
```

Use the binary asset named Forward. A separate shader asset has the same name. The first eight bytes of Town give two counts. Reading the least significant byte first gives 146,495 positions and 30,342 appearance records.

```python
n, m = unpack_from("<II", town)
table = 8 + 12*n
lookup = table + 8*m
assert (table, lookup, lookup + 2*n) == (1757948, 2000684, len(town))
rows = list(iter_unpack("<HH4B", town[table:lookup]))
keys = unpack_from(f"<{n}H", town, lookup)
assert max(keys) == m-1
print(unpack_from("<3f", town, 8), rows[keys[0]])
```

The first position is approximately (−162, 0.167, −53). It selects appearance zero, containing (0, 0, 69, 104, 72, 29). Two unsigned 16-bit values and four bytes occupy eight bytes. The final byte selects a material. A material tells the shader how to color a surface.

```mermaid
flowchart LR
    I[Local triangle index] --> B[Add page base]
    B --> P[Three position floats]
    B --> K[Appearance index]
    K --> T[Shared eight byte record]
    T --> U[Two texture coordinates]
    T --> C[Color and tag]
    U --> D[District shader]
    C --> D
    P --> D
```

The `district` entry at lines 104311–104315 supports this interpretation. A normalized byte arrives as a number between zero and one. Multiplication by 255 recovers the integer. Values of 100 or more share kind 20 while retaining their original value in the tint.

```wgsl
let tag = round((c.w * 255f));
let kind_2 = select(tag, 20f, (tag >= 100f));
let _e15 = projectWorld(instance_1, p, vec3<f32>(uv, kind_2), vec4<f32>(c.xyz, tag));
```

The array boundaries and matching material behavior support this decoding. They leave open how the program expands the compact data before a draw. A renderer could build one 20-byte vertex per position by placing the eight appearance bytes after the three floats.

## Check every triangle page

An unsigned 16-bit index can address only 65,536 different points. The town has more than twice that number. Its first index file begins with five pairs after a four-byte count. Interpret each pair as a starting vertex and a count of indices. A page is one such group with its own numbering starting at zero.

| Page | Base vertex | Index count | Largest local index | Triangles | First byte of indices |
| --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 | 21,426 | 9,708 | 7,142 | TownFaces 44 |
| 1 | 9,709 | 112,848 | 42,576 | 37,616 | TownFaces 42,896 |
| 2 | 52,286 | 166,158 | 65,532 | 55,386 | TownFaces 268,592 |
| 3 | 117,819 | 46,596 | 12,828 | 15,532 | TownFaces 600,908 |
| 4 | 130,648 | 39,882 | 15,846 | 13,294 | TownNear 0 |

Check that each page uses every vertex up to the next base. This is stronger evidence than checking that the file length is divisible by six.

```python
assert unpack_from("<I", faces)[0] == 5
pages = list(iter_unpack("<II", faces[4:44]))
cursor = 44
for j, (base, count) in enumerate(pages):
    limit = pages[j+1][0] if j+1 < len(pages) else n
    block = faces[cursor:cursor+2*count] if j < 4 else near
    assert len(block) == 2*count and count % 3 == 0
    indices = unpack_from(f"<{count}H", block)
    assert set(indices) == set(range(limit-base))
    print(j, base, count, max(indices), count//3)
    if j < 4:
        cursor += len(block)
assert cursor == 694100 and len(faces)-cursor == 3864
```

Page two can contain 166,158 indices because triangles reuse points. Its final possible referenced vertex is 52,286 + 65,532 = 117,818. Page three begins at 117,819. The fifth page needs exactly 79,764 bytes. TownNear provides them. For page 4, the positions span z from about 3.41 to 24.31. Pages 1, 2 and 3 lie entirely at negative z.

**Key insight.** The five pages cover the whole vertex array with small local indices. The remaining 3,864 bytes of TownFaces have an unconfirmed purpose. Preserve them separately. Drawing them as more triangles would add unsupported geometry.

## Repeat a block without repeating the camera

The Pitch shader tests `camera.light.w < −2.5` for walking at lines 102620–102621. A single mesh can appear in several places through instancing. Each copy receives an integer instance number. Lines 102962–102965 shift ordinary district copies.

```wgsl
shift = (f32(instance_3) * 30f);
let _e1029 = offset_1.x;
let _e1030 = shift;
offset_1.x = (_e1029 - _e1030);
```

A shop at local x = 12 can therefore appear at 12, −18, −48 and −78 for instances zero through three. The fragment code at lines 104833–104872 keeps the ordinary district within local x from −2.5 inclusive to 27.5 exclusive. At distances along the street from 49 to 68, a pixel hash progressively drops samples. This softens the far cutoff.

The ground needs the same repetition. Lines 103047–103048 define the coordinate used at lines 103713–103717.

```wgsl
fn streetX(x_3: f32) -> f32 {
    return ((fract(((x_3 + 2.5f) / 30f)) * 30f) - 2.5f);
```

The fractional part of −0.2 is 0.8 because the floor is −1. Test x = −8.5. Add 2.5, divide by 30 and take that fractional part. The result after rescaling is 21.5. A programming language with signed remainder needs extra care for negative inputs.

Instances four and above take a different branch. Lines 102652–102700 retain plant kinds 23, 24, 25 and 33 within a depth band. Lines 102952–102958 move them into another garden.

```wgsl
let q_3 = (_e979.xz - vec2<f32>(23.2f, -21f));
let root_3 = (5f - (30f * f32((instance_3 - 4u))));
let garden = vec2<f32>(((root_3 + (0.81f * q_3.x)) + (0.25f * q_3.y)), ((-13.8f - (0.25f * q_3.x)) - (0.81f * q_3.y)));
```

The coefficients change scale and orientation. This allows different silhouettes across the road with the same plant vertices. The branches establish possible placements. We cannot count submitted instances from them.

## Bend the path and separate the layers

A straight repetition would expose the end of the street. The shader computes a moving reference from the camera's horizontal position. See lines 102545–102550.

```wgsl
fn promenade(x_1: f32) -> f32 {
    let along = camera.eye.x;
    return (((30f * ((smoothstep(-7.1f, 1.9f, along) * 0.5f) + (smoothstep(10.1f, 19.1f, along) * 0.5f))) - 15f) - x_1);
```

`smoothstep` rises smoothly from zero to one between its first two arguments. It equals one half at their midpoint. With the camera at x = 5 the first transition has finished and the second has yet to start. The reference is zero. At world x = −38 the promenade value is 38.

Lines 103049–103051 turn this distance into a lateral offset.

```wgsl
fn bend(x_4: f32) -> f32 {
    let _e1 = promenade(x_4);
    return (10.6f * smoothstep(19f, 57f, _e1));
```

At 38 the bend is 5.3. Lines 103868–103875 subtract this bend before measuring the distance to the path center at −18.38. Thus the center moves to z = −13.08. Grass uses the same bend to exclude blades within 1.265 units at lines 104385–104388. The separate `rise` function raises the ground by up to 0.79 units. Lines 104553–104558 add the rise to grass too.

Parallax describes the different apparent speeds of nearby and distant objects. Lines 102490–102493 calculate the horizontal coordinate and depth relative to the camera.

```wgsl
let dx = dot(offset, a_1.xy);
let dz = dot(offset, vec2<f32>(-(a_1.y), a_1.x));
let up = ((eye.w * height) - (eye.z * dz));
let depth_1 = ((lens.z - (eye.w * dz)) - (eye.z * height));
```

Line 102518 supplies depth as the fourth clip coordinate. Perspective division makes the same sideways displacement at depth eight appear three times as large as at depth 24, with fixed orientation and lens. Kinds 29 and 31 receive special treatment. Lines 102940–102947 use their own coordinates without the usual camera translation. This can make a distant skyline appear stationary as props move.

```mermaid
flowchart TD
    E[Camera position] --> R[Promenade distance]
    R --> B[Bend path]
    R --> H[Raise ground]
    B --> P[Stone pattern]
    B --> G[Exclude grass from path]
    H --> G
    H --> D[Place nearby scenery]
    E --> D
    D --> C[Perspective projection]
    G --> C
    F[Distant scenery] --> C
    C --> S[Visible surfaces]
    P --> S
```

## Identify the bicycle and backpacks by their indices

Forward uses six floats per point for position and normal. A normal describes surface orientation. Its lookup selects a 16-byte record with three floats, two bytes and one unsigned 16-bit field. The `expandVertex` shader at lines 79101–79102 places the low byte in `position.w` and the next byte in `normal.w`. The latter is the material number.

```python
from collections import Counter
n, m = unpack_from("<II", forward)
table = 8 + 24*n
lookup = table + 16*m
assert lookup + 2*n == len(forward)
rows = list(iter_unpack("<fffBBH", forward[table:lookup]))
keys = unpack_from(f"<{n}H", forward, lookup)
tags = [rows[k][4] for k in keys]
indices = unpack_from("<141732H", triangles)
print(unpack_from("<4I", triangles, len(triangles)-16))
for start, end in [(123060,129792), (129792,141732)]:
    print(Counter(tags[i] for i in indices[start:end]))
```

The trailer reads 129792, 123060, 119892 and 4020. The first two values coincide with clean material boundaries. From 123060 to 129792 the indices use only tags 32 through 39. The remaining 11,940 indices use tags 40 through 47. This yields 2,244 backpack triangles and 3,980 bicycle triangles.

Lines 79295–79324 route the bicycle range to `streetBike` and the bag range to `droppedBag` outside the walk. During the walk the bag range continues through the pose logic. Lines 79182–79185 identify which parts rotate.

```wgsl
if (v_6.position.w > 0f) {
    let hub = vec2<f32>(select(-0.47f, 0.47f, (v_6.position.w > 1f)), 0.297f);
    let r = mat2x2<f32>(t.zw, vec2<f32>(-(t.w), t.z));
    d_1 = vec3<f32>((hub + (r * (q_7.xy - hub))), q_7.z);
```

Subtract the wheel center, rotate the difference, then add the center back. A point at the hub stays still. The normal rotates too. Lines 79190–79198 lean the whole bicycle and add its position. The wheels are 0.94 units apart. Their angle comes from `rig.rolling`. The shader cannot prove that travel distance drives that angle without slipping.

The children also respond to walking. Lines 79440–79448 loosen a shirt hem by changing the blend between two joint matrices. Lines 79501–79504 vary flutter by player.

```wgsl
let flutter = select(_e415, ((_e419 * 7.1f) + (f32(id_9) * 2.1f)), walk);
let trail = select(motion.x, (0.55f * motion.y), walk);
let lift = select(motion.y, (0.42f * motion.z), walk);
let activity = select(motion.z, 0.43f, walk);
```

The difference of 2.1 radians between adjacent identifiers prevents identical flutter. The joint poses still come from external data. These equations cannot recover the recorded hand timing or the ball toss.

## Paint the shop and cast its shadow

At lines 104809–104811 and 104912–104915 the shader estimates two changes in surface position across neighboring pixels. Their cross product gives a direction perpendicular to the surface. This reconstructs a flat normal without storing three extra floats per town vertex.

```wgsl
let normal_2 = normalize(cross(dy_1, dx_2));
let _e233 = town(i_1, normal_2, uvWidth_2);
```

The awning offers a direct test of the appearance records. Kind 36 invokes `awning` at lines 104141–104144. Lines 104049–104058 use the horizontal texture coordinate to make stripes. The second coordinate holds two color channels.

```wgsl
let gb = round((uv_8.y * 65535f));
let g = floor((gb / 256f));
let cream_1 = (vec3<f32>(255f, g, (gb - (g * 256f))) / vec3(255f));
```

The first kind 36 record reads (0, 60861, 230, 72, 56, 36). Divide 60861 by 256. The quotient is 237 and the remainder is 189. The stripe colors are red (230, 72, 56) and cream (255, 237, 189). The pixel width controls how strongly the stripes blend at a distance. This is procedural texturing, where arithmetic supplies detail on a surface.

Lines 104611–104622 describe a second projection for the town's shadow map. A shadow map stores the nearest depth seen from a light. Both the writer and reader use `sunTown` at lines 103174–103175.

```wgsl
return ((((p_10.xz + (vec2<f32>(1.56f, 0.88f) * p_10.y)) + vec2<f32>(0f, 19f)) / vec2<f32>(120f, 80f)) + vec2(0.5f));
```

A point two units above the pavement projects 3.12 units along x and 1.76 along z. The writer encodes height as `0.985 − 0.042 × height`. It pushes tags 29 through 99 beyond the normal depth range. The reader at lines 103580–103592 adds a small height offset to reduce false self-shadowing and averages four comparisons. This is evidence for shadow filtering. The update frequency of the map remains unknown.

Players receive a distinct edge light. Lines 81723–81726 favor surfaces facing away from the viewer but toward the light.

```wgsl
let angle = (((1f - facing) + (0.204f * light_1)) + flick);
let rim_1 = (smoothstep(0.562f, 0.628f, angle) * smoothstep(0.157f, 0.238f, light_1));
```

The town fades toward an atmospheric color with distance at lines 104981–104985. The walking branch also writes a focus weight into the fourth output channel at lines 103203–103208 and 104993–105001. This gives later image passes a way to distinguish depth layers. Identifying the exact blur chain would require a frame capture with pass bindings.

[Continue to the rebuild](05-rebuild.md) to compare those mechanisms with the implementation choices in the local project.

## Reproduce a seam on the left side

A street should look the same after moving exactly one block. Here Python's fmod keeps the sign of the dividend. The percent operator with a positive divisor gives the nonnegative remainder needed by the shader.

```python
from math import fmod
for x in (-8.5, 21.5, 51.5):
    print(x, fmod(x + 2.5, 30) - 2.5, (x + 2.5) % 30 - 2.5)
```

The middle column returns −8.5 for the first position, outside the permitted block. The last column gives 21.5 three times. A port tested only on the right side would miss this. Apply wrapping to the repeated scenery. Keep the camera's travel continuous so a velocity computed across the boundary does not jump by an entire block.
