# Turn packed points into eight animated players

The remake reads one character mesh and draws it many times. A mesh is a set of points and a list of triangles that join them. Each point also carries instructions for motion and color. This chapter follows one knee from its original bytes to its position during a run.

Start with [the native frame](16-wgpu.md) for the drawing commands. [The original shaders](03-shaders.md) explain the larger joint system in the supplied game. The simplified joint equations below belong to the remake.

## Make one triangle by hand

Mark three dots on paper. Write 0, 1 and 2 beside them. Draw a line from 0 to 1, then to 2, then back to 0. The dots are vertices. The list `0, 1, 2` contains indices. Add a fourth dot and connect `0, 2, 3`. Both triangles share the diagonal from 0 to 2. Move dot 2 and both triangles change together.

The character stores two more kinds of number. A joint number tells the shader which movement to follow. A weight tells it how much to follow a second joint. At weight zero a point follows only the first joint. At one it follows only the second. At a quarter it moves one quarter of the way between the two results. This keeps skin connected while a knee bends. See `Stadium.wgsl:119–123`.

## Locate the right data

The same name can refer to different types of assets. The export contains a shader named `Forward` and a binary asset named `Forward`. Only the binary asset contains the vertex data used here.

`design/extract.py:8–31` checks the file against the name of the supplied export. It runs `design/inventory.py` to enumerate records. The extraction table covers two paintings, two fonts, five binary assets and seventeen sound files.

```python
if kind in ('ImageAsset','BlobAsset','FontAsset','AudioAsset'):
    pending = paths.get(ast.literal_eval(fields)['name'])
elif kind == 'FileAssetContents' and pending:
    length, prefix = ast.literal_eval(fields)['bytes']
    start = data.index(bytes.fromhex(prefix), int(offset), int(offset)+24)
    (root/pending).write_bytes(data[start:start+length])
    pending = None
```

The search looks for the first recorded bytes near the content record. This is a file-specific conversion. It relies on record order and known prefixes. Do not assume another export uses these names or this arrangement. With the supplied file and the sibling runtime present, rebuild the geometry from the root in this order.

```sh
mkdir -p assets
python3 design/extract.py
python3 design/geometry.py
python3 design/street.py
rive . --test
```

These commands replace the derived assets. Keep edits to those files separately. The first program puts `Forward.bin` and `Triangles.bin` under `build`. The second writes the four mesh files under `assets`. The third writes `Street.bin`, `Blocks.bin` and `Walk.bin`. It keeps the full character index list for the street, including the backpack and bicycle. See `design/street.py:32–50` and [the original town](04a-street.md).

## Decode a vertex without guessing its boundaries

The first eight bytes of `Forward.bin` contain two unsigned 32-bit integers. The less-than sign in the Python format string selects little-endian byte order. The number 26 in the size check includes 24 bytes of geometry and a separate two-byte lookup per vertex. See `design/geometry.py:9–14`.

```python
n, m = unpack_from('<II', data)
assert len(data) == 8 + 26*n + 16*m
lookup = 8+24*n
indices = lookup + 16*m
```

The supplied values are `n = 26,891` and `m = 7,189`. The table gives byte offsets from the start of the binary asset. Each end offset is the first byte after the range.

| Data | Start | End | Interpretation |
|---|---:|---:|---|
| Header | 0 | 8 | Two counts |
| Position and normal | 8 | 645392 | Six floating-point numbers per vertex |
| Shared attributes | 645392 | 760416 | Three floats, two bytes and one unsigned 16-bit value per record |
| Attribute references | 760416 | 814198 | One unsigned 16-bit record number per vertex |

A vertex gives a point on a surface. Its normal is a direction perpendicular to that surface. Later, the shader compares it with the light direction. The attribute references select data that several vertices can share.

```mermaid
flowchart TD
    I[Vertex number i] --> P[Read six floats at 8 plus 24 times i]
    I --> R[Read reference at 760416 plus 2 times i]
    R --> C{Reference below 7189}
    C -->|No| X[Stop conversion]
    C -->|Yes| A[Read 16 bytes at 645392 plus 16 times reference]
    P --> V[Pack twelve floats in Kids.bin]
    A --> V
    V --> S[Shader reads three groups of four]
```

The read and repack loop at `design/geometry.py:17–23` makes this indirection explicit.

```python
attr, = unpack_from('<H',data,indices+i*2)
assert attr < m
xyz = unpack_from('<6f',data,8+24*i)
weight, u, v, bone, tag, other = unpack_from('<fffBBH',data,lookup+16*attr)
tags.append(tag)
verts.extend(pack('<12f',*xyz[:3],bone,*xyz[3:],tag,weight,other,u,v))
```

The output for vertex zero starts with approximately `(0.136, 1.196, 0, 1)`. Its next group is `(0.93449, −0.356, 0, 2)`. The last group is `(0, 1, 0, 1.196)`. The last two values are preserved attributes. They have no required range of zero to one in this data.

| Byte offset in output vertex | Four values | Shader input |
|---|---|---|
| 0 | Rest position and primary joint | `pos` |
| 16 | Rest normal and material number | `norm` |
| 32 | Blend weight, secondary joint and two attributes | `info` |

The fixed 48-byte vertex record simplifies the draw pipeline. It also expands the file to 1,290,768 bytes. This trade exchanges storage for a layout that the graphics hardware can read directly.

## Interpret the triangle stream separately

The last table in `Forward.bin` selects attributes. The file `Triangles.bin` selects vertices. Confusing these two tables produces the wrong topology. Topology describes which points connect.

`design/geometry.py:24–31` excludes a 16-byte trailer and removes triangles with accessory tags from 32 through 48. This selection is specific to the supplied game.

```python
assert len(faces) == 141732*2+16
triangles = bytearray()
for tri in iter_unpack('<HHH',faces[:-16]):
    if all(tags[i]<32 or tags[i]>=49 for i in tri):
        triangles.extend(pack('<HHH',*tri))
```

The input contains 47,244 triangles. The filtered result has 41,020 triangles and 123,060 indices. The first two triangles use corners `(0,20,21)` and `(0,21,1)`. They share the edge between zero and 21. The converter retains the original vertex numbers. The largest used number is 23,552. Reordering or shrinking the vertex file requires a matching change to every affected index.

**Key insight.** Filtering a face list leaves the original vertex addresses stable. The program can change the set of visible parts without changing the rig. A rig is the set of joints that control a mesh.

## Connect the uniform buffer to the rig

During a match the game updates nineteen rows of four floats. A float stores a number that can have a fractional part. On the street only rows zero and two are rewritten before the early return at `Field.luau:58–62`. `Field.luau:51–75` writes the rows. `Stadium.wgsl:2–8` declares their order.

```wgsl
struct MatchFrame {
    camera: vec4<f32>,
    ball: vec4<f32>,
    play: vec4<f32>,
    player: array<vec4<f32>,8>,
    motion: array<vec4<f32>,8>,
}
```

Each row occupies sixteen bytes. Each field in the following table is a 32-bit float, including numeric indices and flags. Player number `i` runs from zero through seven on the shader side.

| Row | Byte offset | Values in order |
|---|---:|---|
| 0 | 0 | Camera horizontal position, camera depth, zoom, night mix |
| 1 | 16 | Ball horizontal position, height, depth, flash time |
| 2 | 32 | Clock, selected player, goal time remaining, windup time remaining |
| 3 + i | 48 + 16i | Horizontal position, depth, heading in radians, running phase |
| 11 + i | 176 + 16i | Bicycle motion, celebration, stride weight, shot swing |

The third row converts the selected player from one-based to zero-based indexing. See `Field.luau:63–65`.

```luau
row(0,g.cam,g.depth,g.zoom,g.dark)
row(1,g.x,g.h,g.z,g.flash)
row(2,g.clock,g.active-1,g.goal,g.wind)
```

Player four in Luau becomes index three. Its position starts at byte 96. Its motion starts at byte 224. The last motion row ends at byte 304. When two players seem to share movement, inspect these offsets before changing animation code.

The instance number selects a player. In `Stadium.wgsl:95–102` the remainder after division by eight gives the same identity to instances three and eleven.

```wgsl
let tag=u32(norm.w);
let id=instance%8u;
```

Instance three draws the player. Instance eleven draws its projected shadow. Hair uses the same identity. `Stadium.wgsl:111–118` accepts a different combination of material numbers for each player.

```wgsl
let style=array<u32,8>(18u,21u,49u,23u,24u,25u,29u,50u);
```

Unused hair vertices move to a common location outside the clipping volume. All corners in each retained player triangle have the same material tag in these assets. This avoids stretched triangles between accepted and rejected corners. The graphics processor still reads those vertices. Splitting hairstyle index ranges could reduce this work at the cost of extra draws.

## Rotate a real knee

A joint pivot is a fixed center of rotation. Subtract the pivot, rotate the displacement and add the pivot back. A lower leg moves about its knee and then follows the thigh about the hip. `Stadium.wgsl:47–68` applies those operations in that order.

```wgsl
            let knee=vec2(0.,.66)*point;
            p=rotate(p-knee,bend)+knee;
```

The outer movement rotates both joints around the same hip.

```wgsl
let hip=vec2(0.,1.2)*point;
p=rotate(p-hip,forward)+hip;
```

Take vertex 19,150 in `assets/Kids.bin`. Its first two position values are approximately `(−0.09275, 0.543)`. Joint four is primary. Joint five has weight 0.78481. A full turn measures 2π radians. A quarter turn measures π/2. Set the run phase to that quarter turn, the stride weight to one and the bicycle, celebration and shot values to zero.

1. Joint four uses cycle 0.25. The ankle target is approximately (−0.25882, 0.92062) relative to the hip, with positive distance down.
2. Find the distance by squaring both components, adding them and taking the square root. Divide that length by 1.08. Taking the inverse cosine gives 0.48329 radians. Adding the angle toward the ankle gives a thigh angle of 0.20923.
3. Rotate the rest point around (0, 1.2). Joint four gives (0.04573, 0.53806). Joint five first rotates around (0, 0.66) by −0.96659 radians. After the thigh rotation it gives (−0.03562, 0.65048).
4. Weight the first result by 0.21519 and the second by 0.78481. Their sum is (−0.01811, 0.62629) before the shared transform.

The shader actually applies the common body transform before mixing. Both joints use the same final rotation and translation for this example. This makes the two calculations equivalent. See `Stadium.wgsl:87–92,119–123`.

```wgsl
p=mix(articulate(p,a,player,motion,1.),articulate(p,b,player,motion,1.),info.x);
n=mix(articulate(n,a,player,motion,0.),articulate(n,b,player,motion,0.),info.x);
p=p*.87+vec3(player.x,0.,player.y);
```

The last argument is one for points and zero for normals. Translation moves a point. A direction should only rotate here. The fragment shader normalizes the blended direction before lighting. Nonuniform model scaling would require a different normal transformation.

```mermaid
flowchart LR
    P[Rest point with accepted material] --> A[Primary joint and shared body transform]
    P --> B[Secondary joint and shared body transform]
    A --> C[Weighted position]
    B --> C
    C --> D[Scale and place on pitch]
    D --> E{Instance below eight}
    E -->|Yes| F[Project player]
    E -->|No| G[Flatten and shear]
    G --> H[Project shadow]
    N[Rest normal] --> R[Rotate both directions without translation]
    R --> S[Blend directions]
    F --> T[Interpolate on body triangle]
    S --> T
    T --> U[Normalize in fragment shader]
```

## Solve the leg from a target foot

Why does the knee use an inverse cosine? The hip sits at height 1.20, the knee at 0.66 and the ankle at 0.12. Both segments have length 0.54. Draw a line from hip to ankle. The knee lies on a line perpendicular to the hip-to-ankle line through its midpoint. Both possible bends have equal lengths. The negative bend in the shader selects a side. Half the target distance divided by 0.54 gives the cosine of the angle between the thigh and that line. This is the source of the denominator 1.08 at `Stadium.wgsl:54`.

```wgsl
let kneeAngle=acos(clamp(length(vec2(footX,footY))/1.08,.05,1.));
let base=atan2(footX,footY)+kneeAngle;
```

This is a two-segment inverse kinematics calculation. You choose the end position and solve for rotations. Equal and opposite offsets from the target direction make the sideways contributions cancel. The knee angle relative to the thigh therefore changes by twice the offset. At a target distance of 0.54, the offset is 60 degrees. The bend is −120 degrees. At 1.08, the offset and relative bend reach zero. The direction toward the target can still be nonzero. The lower clamp of 0.05 also limits folding for distances below 0.054. A farther target would ask the inverse cosine to accept a number above one. Clamping straightens the leg and leaves the ankle short of that target.

The shader computes a local target from the running phase. During stance the ankle moves backward to compensate for forward motion. During recovery the foot rises and swings forward. `Match.luau:383–405` advances phase with distance traveled. This prevents a stationary child from completing a full run cycle just because time passes.

```luau
local old=p.run
p.run+=travel*(if travel>dt*8 then 1.7 else 2.22)
```

Estimate the remaining slide. With a steady ordinary run, one stance spans 0.34 of a turn. The player travels `0.34 × 2π / 2.22 ≈ 0.962` world units. The shader requests 1.10 local units of backward motion. Model scale converts this to `1.10 × 0.87 = 0.957`. The two values nearly cancel. At the faster rate of 1.7, travel rises to 1.257. The same reach can leave about 0.30 units of forward slide. These estimates omit leg extension limits, turns, body sway and changes of stride weight.

Test by tracking a planted ankle relative to a painted line over several frames. Use world coordinates to exclude camera motion. If the ankle creeps forward only during a burst, changing the ordinary run rate would damage the better match. Adjust stance duration for the faster rate or keep a contact point in world coordinates. The second choice needs per-foot state and rules for releasing the foot during turns.

## Check an animation in isolation

Start with one player and one frozen phase. Inspect the shoe, knee, sleeve and head. Advance the phase by a quarter turn. In `Stadium.wgsl:69–92` the arms swing in the opposite direction to the legs. The elbow bends before the shoulder rotates. The body then leans and turns. A sudden split at a joint usually warrants a check of the two joint numbers and the blend weight.

The simplified shader uses shared pivots for several joint numbers. It does not reproduce the full matrix palette of the supplied game. For a larger skeleton, compute each animated joint transform once. Multiply it by the inverse rest transform. Then blend the resulting transforms at each vertex. A rest pose must reproduce the input mesh before you add a run cycle.

Continue with [light, ground and shadows](18-lighting.md). Refer back to [the two indexed draws](16-wgpu.md) when comparing vertex counts with the final image.
