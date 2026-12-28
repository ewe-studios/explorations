# Light the park and keep the nearest surface visible

The pitch combines two park paintings with real triangles. The shader changes the grass, uniforms and background together when night falls. It uses a depth buffer to decide which triangles remain visible. It uses a second set of player instances to cast shadows.

[Mesh construction](17-mesh.md) covers the inputs. [The original shader study](03-shaders.md) describes additional passes in the supplied export. This chapter follows the smaller implementation in `Stadium.wgsl`.

## Try one square of the picture

Hold a pencil in front of a picture. Move a finger between the pencil and your eye. At one spot you can see the picture, then the pencil, then the finger. A depth buffer remembers the distance score of the nearest surface seen at that spot. In this game smaller scores win. The score is a transformed number, so 0.5 does not mean half a meter.

Light solves another problem. A shirt has a sunny side and a shaded side. Imagine a small arrow pointing straight out from each patch of cloth. The arrow is called a normal. The shader compares its direction with the direction of the light. It groups similar answers into a few shades. This gives a moving surface the simple bands of color of a drawing. See `Stadium.wgsl:201–204,221–224`.

## Build the scene in layers

Each primitive has a material number. A primitive is a shape the graphics processor knows how to draw. Here each primitive is a triangle. A rectangle consists of two triangles. A shader can treat a rectangle as a surface on which to calculate an entire landscape.

`design/geometry.py:36–45` writes the first four points of the environment. The two-dimensional coordinates run from minus one to one. The value 100 identifies the background rectangle.

```python
surface([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],100)
```

The helper `surface` uses the same diagonal in every four-point patch. At `design/geometry.py:39–43`, `i` is the number of vertices already in the buffer.

```python
triangles.extend(pack('<6H',i,i+1,i+2,i,i+2,i+3))
```

A count of the generated records in `assets/Ground.bin` gives the following totals. The tag at byte 28 of each 48-byte record determines its group.

| Tag | Geometry | Vertices | Triangles | How the image changes |
|---|---|---:|---:|---|
| 100 | Background rectangle | 4 | 2 | Camera moves the painting and the ground pattern |
| 101 | Ball | 2304 | 1152 | Ball position and panel orientation change |
| 102 | Goal frames | 448 | 224 | Camera projection changes |
| 103 | Net strands | 9120 | 4560 | A goal displaces the points |
| 104 | Grass | 30000 | 10000 | Tips move with time |

The 15,938 triangles include narrow or collapsed triangles near the poles of the ball. A submitted triangle count measures input. It does not count visible pixels.

```mermaid
flowchart TD
    V[Fragment reads tag after vertex processing] --> T{Material}
    T -->|100| B[Painted park and ground pattern]
    T -->|101| F[Ball pattern]
    T -->|102 or 103| G[Frame or net surface]
    T -->|104| H[Grass color from ground coordinates]
    T -->|Player| S[Kit or skin with light bands]
    T -->|105| D[Shadow uses original horizontal turf coordinates]
    F --> L[Apply surface lighting]
    G --> L
    S --> L
    B --> C[Candidate color]
    H --> C
    D --> C
    L --> C
```

## Use a depth value at every sample

A depth buffer holds a number for each sample in the target image. Nearer surfaces have lower values in this pipeline. A clear operation sets the initial depth to one. A passing triangle updates the color and depth. A failed triangle leaves both unchanged. The implementation may reject hidden samples early.

The Rust settings in `design/shader-check/src/main.rs:36–42` match `Field.luau:36–37`.

```rust
depth_write_enabled: Some(true),
depth_compare: Some(CompareFunction::LessEqual),
```

The background vertex path at `Stadium.wgsl:103–107` sends every corner to the far end of the depth range. It skips the camera projection.

```wgsl
out.clip=vec4(p.xy,.9999,1.);
```

The graphics processor divides the first three coordinates by the fourth before mapping the point to the screen. Here the divisor is one. The background depth is therefore 0.9999. For a player at camera-relative ground depth zero, `project` returns depth 0.92 after division. The player wins at shared samples.

At camera-relative ground depth five, the divisor is approximately 0.86842. The projected depth becomes approximately 0.90788. At camera-relative ground depth minus five, it becomes approximately 0.92930. A player near the lower edge can cover a farther player. See `Stadium.wgsl:23–28`.

**Key insight.** The painted turf has one far depth at every pixel. The grass blades have real depths. A blade can cover a boot. The painted floor cannot hide a boot that moves below it. A port that needs underground clipping can add a depth-writing ground plane or clip the geometry explicitly.

```mermaid
flowchart LR
    A[Clear one sample to depth 1] --> B[Background 0.9999 passes]
    B --> C[Player at depth 0.92 passes]
    C --> D{Next candidate}
    D -->|0.92930| E[Keep player at 0.92]
    D -->|0.90788| F[Replace with nearer surface]
    D -->|0.92| G[Equal passes and later color wins]
```

## Blend the two paintings

`assets/Park.jpg` and `assets/Floodlit.jpg` each store 2172 by 724 pixels. The native exercise converts them to four eight-bit channels. Together the uncompressed base images occupy 12,580,224 bytes before any row padding or driver overhead. The compressed file lengths do not measure texture memory.

`design/shader-check/src/main.rs:47–84` allocates one resolution level and uses linear filtering for both magnification and reduction.

```rust
let day = img("assets/Park.jpg");
let night = img("assets/Floodlit.jpg");
let sampler = d.create_sampler(&SamplerDescriptor {
    mag_filter: FilterMode::Linear,
    min_filter: FilterMode::Linear,
    ..Default::default()
});
```

Linear filtering blends neighboring samples between image pixels. The shader uses two coordinates, traditionally called `u` and `v`, to locate a point in a texture. Zero and one describe opposite edges. `Stadium.wgsl:185–187` samples the same point in both paintings at resolution level zero.

```wgsl
let day=textureSampleLevel(daylight,linearSampler,uv,0.).rgb;
let night=textureSampleLevel(floodlit,linearSampler,uv,0.).rgb;
var scene=mix(day,night,dark);
```

For `dark = 0.25`, the result contains 75 percent of the day sample and 25 percent of the night sample. A mismatched tree or roof in the two paintings would show a double edge during the change.

The native paths use `Rgba8Unorm`. Each stored channel maps from 0 through 255 to 0 through 1. This format does not request automatic conversion from the standard red, green and blue transfer curve. A port that changes to `Rgba8UnormSrgb` changes how the sampler interprets colors. Compare intermediate gray patches and final output before adjusting the light. A second conversion at presentation can alter the result again.

The transition rate comes from `Match.luau:303–305`.

```luau
g.dark+=((if g.night then 1 else 0)-g.dark)*dt*5
```

The symbol `+=` adds the expression on the right to the previous value. The quantity `dt` is the duration of this step in seconds. At sixty equal steps per second, each step closes one twelfth of the remaining gap. Starting in daylight, the first value is about 0.08333. After sixty steps the value is approximately 0.99460. A second toggle reverses the approach from the current value. A switch that sets the mix directly to zero or one would lose this behavior.

## Predict the midpoint before tuning the light

Inspect the upload at `design/shader-check/src/main.rs:14,68–79`. The image helper uses the same `Rgba8Unorm` format as the color target. An unsigned normalized byte becomes its value divided by 255. This format performs no automatic conversion from display-encoded colors to linear light. The following experiment explains why that choice matters even with identical shader source.

Imagine two perfectly aligned patches of sky with channel values 0 and 255. At equal weights the shader sees 0.5 and writes roughly 128. In a second pipeline, convert the inputs to linear light, mix them, then encode the result for a standard sRGB display. Linear 0.5 becomes about 188. The same interpolation weight now looks lighter.

```python
def encode_srgb(x):
    return 12.92*x if x <= .0031308 else 1.055*x**(1/2.4) - .055

print(round(255*.5), round(255*encode_srgb(.5)))
```

Use these as diagnostic colors. A large shift toward 188 in a neutral test patch can indicate an extra output conversion. Check texture views, attachment format and final presentation before adjusting the art. If both endpoints agree and only the midpoint differs, inspect the space in which the shader interpolates. We need an actual capture to establish the live host's conversions.

A second experiment concerns distance. Level zero is the full-size image. A mipmap is a sequence of prefiltered images with each dimension halved. Sampling a smaller level can prevent fine roofs from flickering when the camera pulls away. Generating a complete chain costs roughly one third more texels, from the series `1/4 + 1/16 + …`. The current explicit level-zero fetch would ignore those new levels. Change the sampling policy too. Check the camera pan at several speeds. A still comparison can show softer roof edges while missing an improvement in motion.

## Make turf stable under camera motion

Use ground coordinates for noise. A fixed patch of ground then keeps its color when the camera moves. A pattern calculated from screen pixels alone would slide over players.

`Stadium.wgsl:146–159` rounds two differently scaled positions down to whole numbers. For example, `floor(−0.2)` gives −1. The shader uses these addresses to form two grids. The function `noise` transforms each cell address into a repeatable fractional value.

```wgsl
let clump=noise(floor(p*vec2(7.,12.)));
let blade=noise(floor(p*vec2(39.,25.)));
```

The first grid changes roughly seven times per horizontal world unit. The second changes 39 times. Broad sine and cosine waves vary the boundary between light and shade. The shader adds shorter variations to the resulting color. Very fine cells can flicker during camera movement. For a distant shot, reduce their contrast once a cell covers less than one pixel.

Real triangles add a second scale of detail. `design/geometry.py:92–100` uses a fixed seed of 92. This makes comparisons repeatable for the same generator. The blade base stays at height zero. Only the upper vertex moves horizontally at `Stadium.wgsl:138–140`.

```wgsl
p.x+=sin(frame.play.x*2.+p.x)*p.y*.27;
```

A tip 0.1 units high shifts by at most 0.027 units. The feet of the blade stay fixed because the formula multiplies by height.

The center circle uses a distance to a mathematical boundary. `Stadium.wgsl:160–167` measures the absolute difference between the distance from midfield and radius three.

```wgsl
let chalk=min(min(touch,box),min(max(q.x,q.y-9.),abs(length(p)-3.)));
col=mix(col,vec3(.99,.99,.81),(.68-.24*dark)*(1.-smoothstep(.027,.081,chalk)));
```

The minimum chooses the nearest marking. `smoothstep` returns zero below its lower threshold and one above the upper threshold. Between the thresholds it uses a smooth cubic curve. Subtracting this result from one makes the chalk brightest near a line. The same method places the yellow selection ring around the active player. Its radius is 0.54 world units.

## Turn a surface direction into a band of color

The fragment stage receives a normal interpolated across the triangle. It first restores its length to one. The dot product of two unit directions is one when they agree, zero at a right angle and minus one when they oppose each other. See `Stadium.wgsl:201–202`.

```wgsl
let n=normalize(v.normal);
let lit=dot(n,normalize(vec3(-.69,.74,.37)));
```

The light direction favors upward-facing surfaces. The shader uses two short transition intervals to obtain three apparent tones. See `Stadium.wgsl:221–223`.

```wgsl
let shade=.62+.28*smoothstep(-.07,.04,lit)+.22*smoothstep(.48,.6,lit);
let rim=pow(1.-abs(n.z),3.)*max(0.,lit);
```

A surface at −0.4 receives a multiplier of 0.62. At 0.25 it receives 0.90. At 0.8 it receives 1.12. The rim is strongest where the normal has a small depth component and faces the light. The shader adds a warm tint there. This approximates an edge highlight for the side camera. It would need a view-dependent direction for a freely rotating camera.

## Project each moving shadow

Instances eight through fifteen inherit the same body poses as instances zero through seven. `Stadium.wgsl:124–128` flattens the animated positions.

```wgsl
out.local=p-vec3(player.x,0.,player.y);
p=vec3(p.x+p.y*.82,.008,p.z+p.y*.31);
out.item.x=105u;
```

A head two units above the ground shifts 1.64 units horizontally and 0.62 in depth. A foot at ground level stays in place. The shadow fragment uses a darkened turf sample at `Stadium.wgsl:200`. It replaces color. It cannot receive a correct shadow on a vertical goalpost. The shader samples turf using the original horizontal point, so fine texture can also differ at the shadow edge.

For a port with uneven terrain, test a light-space depth map. Render the animated bodies from the light first. For each visible ground sample, compare the distance from the light against that stored depth. Add a small bias to suppress self-shadow errors. Measure the extra pass and memory before adopting it. [The original shader study](03-shaders.md) identifies the relevant depth programs.

## Budget the alternatives

For a fixed camera, render the same snapshot with and without the eight projected shadow instances in a test port. Count the submitted triangles. The difference is `8 × 41,020 = 328,160` triangles before hair rejection and clipping. The savings in time can be much smaller than the change in triangle count. The background still shades the same pixels. Repeated indices can reuse transformed vertices, and many triangles cover very little screen area.

Predict the failure before switching to a cheaper technique. A flat ellipse needs two triangles per player but loses the raised leg during a bicycle kick. A projected mesh keeps that silhouette on flat turf. A depth map can handle uneven receivers but needs another render target. At 1024 by 1024 with one 32-bit depth sample, that target adds 4,194,304 bytes before implementation overhead. Doubling each dimension multiplies the cost by four.

Place a foot directly beside a goalpost to test contact. If a mapped shadow separates from the shoe, lower the depth bias or tighten the light's viewing bounds. If thin stripes appear on the shoe, the comparison may be hitting its own surface. Inspect the stored depth before increasing the bias. A larger map alone cannot correct mismatched light transforms.

Continue to [camera motion and impact effects](19-effects.md).
