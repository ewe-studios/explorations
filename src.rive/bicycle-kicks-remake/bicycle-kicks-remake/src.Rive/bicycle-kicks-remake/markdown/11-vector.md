# How one vector edge becomes a row of pixels

Rive can place a sharp vector marker over a moving three-dimensional scene because the two drawings keep separate geometry. Both eventually contribute color to the same screen. Start with [the resources](10-resources.md) if you need to locate the files. This chapter follows a single marker on the way to the display.

## Count colored squares first

Draw a square on graph paper. Divide it into four equal boxes. Cover one box with red paper and leave three blue. From across the room the square looks mostly blue. The fraction `1/4` means one part out of four. The decimal `0.25` and the percentage 25% say the same thing.

Now put a second red piece on the **same** box. Red still covers only one quarter. Move it to the next box. Red now covers half. Knowing the number of pieces alone cannot tell you the final color. This is the problem the renderer solves when many pieces describe a single outline. The four-box example illustrates the goal. Rive can also estimate an edge mathematically without dividing each pixel into four samples.

## Start at the player’s head

A camera maps a position in the field to a position on the screen. A pixel is one small square in the output grid. A vector path describes an outline with coordinates, so its edges can cross part of a square. **Coverage** estimates how much of that square the shape occupies. A coverage of 0.25 means one quarter. Opacity controls how much of the covered area you can see through. These are independent numbers.

The local remake makes this distinction easy to see. The field comes from a graphics processing unit (GPU) canvas. The game finishes a render pass, a group of commands that write to the same targets. It supplies the resulting image to the Rive renderer.

Source `Field.luau:106–107`

```luau
    pass:finish()
    r:drawImage(f.target.image,ImageSampler('clamp','clamp','bilinear'),'srcOver',1)
```

Line 83 of `View.luau` selects the active player. The marker commands specify a point above the selected player. They draw a dark border and a smaller gold triangle. The four-point helper repeats its last point. This leaves three distinct corners.

Source `View.luau:101–104`

```luau
    local mark=world(active.x,active.z,2.6)
    local tip=mark.y+sin(g.clock*6)*3
    quad(V(mark.x-14,tip),V(mark.x+14,tip),V(mark.x,tip+18),V(mark.x,tip+18),ink)
    quad(V(mark.x-10,tip+2),V(mark.x+10,tip+2),V(mark.x,tip+15),V(mark.x,tip+15),gold)
```

At x = 640 and a top coordinate of 300, the first base runs from 626 to 654. The tip sits at (640, 318). The base stays 28 artboard units wide as the game camera moves closer. A stationary player keeps the same world coordinates. The projected marker changes screen position. Window resizing can still scale the entire artboard through `Park.luau:4–10`. The size of the marker remains easy to read.

The script resets a path and appends straight edges. A fill covers the area inside this outline. A stroke paints a band along it.

Source `View.luau:26–34`

```luau
    local function quad(a:Vector,b:Vector,d:Vector,e:Vector,c:number)
        path:reset()
        path:moveTo(a)
        path:lineTo(b)
        path:lineTo(d)
        path:lineTo(e)
        path:close()
        show(c)
    end
```

The Luau binding gets the current renderer and converts the script objects to native ones. A renderer is an object that accepts instructions for a picture. Other renderers can implement this interface. We follow the native Rive implementation here. The original game's compiled script uses a separate language. This example traces the editable remake.

Source `../rive-runtime/src/lua/renderer/lua_renderer.cpp:246–255`

```cpp
static int renderer_drawPath(lua_State* L)
{
  auto scriptedRenderer = lua_torive<ScriptedRenderer>(L, 1);
  auto scriptedPath = lua_torive<ScriptedPath>(L, 2);
  auto scriptedPaint = lua_torive<ScriptedPaint>(L, 3);

  auto renderer = scriptedRenderer->validate(L);
  renderer->drawPath(
      scriptedPath->renderPath(L),
      scriptedPaint->renderPaint.get());
```

```mermaid
flowchart TD
    A[Draw actors and ground in Field.draw] --> B[Finish the canvas pass]
    B --> C[Draw the canvas image]
    C --> Q{Playing field visible?}
    Q -->|No| M[Street overlay and return]
    Q -->|Yes| D[Project the selected player in View.draw]
    D --> E[Create dark and gold marker paths]
    E --> F[Luau renderer_drawPath]
    F --> G[RiveRenderer drawPath]
    G --> H[Validate shape and paint]
    H --> I[PathDraw Make]
    I --> J[Apply clip and queue visible work]
```

## Reject work before creating triangles

A malformed stroke can produce invalid screen coordinates. The renderer checks for empty geometry and disabled styles first. Its thickness comparison also rejects a floating-point value that means “not a number.” Every comparison of that value with a positive limit returns false for greater-than. The surrounding negation therefore takes the early return.

Source `../rive-runtime/renderer/src/rive_renderer.cpp:273–278`

```cpp
  if (paint->getIsStroked() &&
      // Use inverse logic to ensure we abort when stroke thickness is NaN.
      !(paint->getThickness() > 0))
  {
    return;
  }
```

The ordinary path route passes the current transform, optional image mapping, path, fill rule, paint, opacity and color to a factory. A transform describes how local coordinates map to the destination. The fill rule defines which regions of a self-crossing outline count as inside.

Source `../rive-runtime/renderer/src/rive_renderer.cpp:511–519`

```cpp
  clipAndPushDraw(gpu::PathDraw::Make(
      m_context,
      m_renderStateStack.back().matrix,
      imageMatrixPtr,
      ref_rcp(path),
      path->getFillRule(),
      paint,
      m_renderStateStack.back().modulatedOpacity,
      m_renderStateStack.back().modulatedColor));
```

The factory returns a draw object or a null pointer. A matrix with zero maximum scale collapses the drawing. Returning early also avoids division by zero in stroke calculations. A further test rejects bounds outside the frame at `../rive-runtime/renderer/src/draw.cpp:1054–1062`.

Source `../rive-runtime/renderer/src/draw.cpp:1007–1014`

```cpp
  const float matrixMaxScale = viewMatrix.findMaxScale();
  if (matrixMaxScale == 0)
  {
    // The matrix is degenerate in float, even if transformCollapses() didn't
    // catch it (e.g., its squared terms underflowed). The path is invisible,
    // and stroke math would divide by this scale.
    return nullptr;
  }
```

Next the renderer builds triangles. [The geometry chapter](12-paths.md) explains how. The hardware turns each triangle into candidate pixel updates called fragments. Several fragments of the same shape can reach one pixel. A translucent shape must still act like one coat of paint.

## Choose the method for concurrent updates

An interlock controls the order of updates when pieces of the drawing meet at the same pixel. Rive selects a method for the frame at `../rive-runtime/renderer/src/render_context.cpp:489–515`. The first applicable rule wins.

| Test in order | Result | Reason for the branch |
|---|---|---|
| Requested samples are nonzero or inkbleed is on | depthStencil | Use depth and mask tests |
| Clockwise override, clockwise support and ordering enabled | clockwise | Exploit the required direction of the outline |
| Raster ordering supported and either enabled or no atomic alternative | rasterOrdering | Coordinate overlapping fragment updates in order |
| Atomic mode supported | atomics | Update one packed integer per pixel with indivisible operations |
| No earlier match | depthStencil | Use the compatibility route |

```mermaid
flowchart TD
    A[Frame descriptor] --> B{Explicit samples or inkbleed}
    B -->|Yes| C[Depth and stencil]
    B -->|No| D{Clockwise allowed and selected}
    D -->|Yes| E[Incremental coverage]
    D -->|No| F{Raster ordering usable}
    F -->|Yes| G[Read and update pixel state in order]
    F -->|No| H{Atomic updates supported}
    H -->|Yes| I[Packed coverage and later resolve]
    H -->|No| J[Fallback sets four samples]
    J --> C
```

Multisample anti-aliasing (MSAA) tests several sample locations per pixel. In a simple four-sample case, one inside sample gives one quarter coverage. A stencil is a per-sample integer mask. A depth test chooses whether a fragment can update the target. This vector frame choice is separate from the depth texture for the kids.

Inkbleed requests a special single-sample path. The code clears the sample count and forces clockwise fills. If the renderer falls back to depth and stencil without that request or an explicit sample count, it selects four samples. See `../rive-runtime/renderer/src/render_context.cpp:534–554`. A feathered edge can still use a separate coverage texture. See `../rive-runtime/renderer/src/draw.cpp:879–903`.

Source `../rive-runtime/renderer/src/render_context.cpp:528–533`

```cpp
  if (m_frameDescriptor.enableInkbleed)
  {
    m_frameDescriptor.msaaSampleCount = 0;
    m_frameDescriptor.clockwiseFillOverride = true;
  }
  m_frameInterlockMode = selectInterlockMode(m_frameDescriptor);
```

## Preserve the original color under a shape

Pixel local storage (PLS) holds data for the pixel across overlapping fragments. The ordered shader declares four logical planes. Each plane stores one kind of value at each pixel. Physical storage depends on the device.

Source `../rive-runtime/renderer/src/shaders/draw_raster_order_path.frag:7–12`

```glsl
PLS_BLOCK_BEGIN
PLS_DECL4F(COLOR_PLANE_IDX, colorBuffer);
PLS_DECLUI(CLIP_PLANE_IDX, clipBuffer);
PLS_DECL4F(SCRATCH_COLOR_PLANE_IDX, scratchColorBuffer);
PLS_DECLUI(COVERAGE_PLANE_IDX, coverageCountBuffer);
PLS_BLOCK_END
```

The coverage count and the path identifier share a word. The shader reads two half-precision numbers. An identifier mismatch makes the earlier count irrelevant. No full-screen clear is necessary for each marker. At the first touch, the shader also saves the underlying color. Later fragments read that saved color. See `../rive-runtime/renderer/src/shaders/draw_raster_order_path.frag:171–190`.

Source `../rive-runtime/renderer/src/shaders/draw_raster_order_path.frag:43–46`

```glsl
  half2 coverageData = unpackHalf2x16(PLS_LOADUI(coverageCountBuffer));
  half coverageBufferID = coverageData.g;
  half coverageCount = coverageBufferID == v_pathID ? coverageData.r
                                                    : make_half(.0);
```

**Key insight.** The second fragment can change the correct answer for the first fragment. The renderer needs the color that existed before either arrived.

Suppose an opaque red shape covers 0.25 of a blue pixel. After the first update the visible red component is 0.25. A second contribution increases total coverage to 0.5. Applying 0.5 red over the current result would give 0.625 red. The correct result uses 0.5 red over the original blue. The shader multiplies premultiplied color by coverage, then adds the uncovered part of the original destination.

Source `../rive-runtime/renderer/src/shaders/draw_raster_order_path.frag:205–210`

```glsl
    color *= coverage;

    // Save paint alpha before destructively updating it with the
    // dstColor.
    half paintAlpha = color.a;
    color += dstColorPremul * (1. - paintAlpha);
```

Stroke coverage uses the maximum of overlapping pieces. This prevents a joint from becoming twice as opaque. Fill coverage adds signed contributions. A boundary traversed in the opposite direction can cancel earlier coverage.

Source `../rive-runtime/renderer/src/shaders/draw_path.vert:451–460`

```glsl
  if (is_stroke(coverages))
  {
    half fragCoverage = find_stroke_coverage(coverages TEXTURE_CONTEXT_FORWARD);
    return max(fragCoverage, initialCoverage);
  }
  else // Fill. (Back-face culling handles the sign of coverages.x.)
  {
    half fragCoverage = find_fill_coverage(coverages TEXTURE_CONTEXT_FORWARD);
    return initialCoverage + fragCoverage;
  }
```

The ordinary fill takes the absolute count and caps it at one. Even-odd fill folds the count back down on alternate intervals. Two full crossings give zero. Three give one. The sign of the path identifier selects this variant when enabled. See `../rive-runtime/renderer/src/shaders/draw_raster_order_path.frag:64–83`.

## Resolve a path when the next one arrives

A bit is a switch with two possible states, zero or one. A 32-bit word groups 32 such switches into a number. Putting one number above another in the same word is like writing a page number before a line number. Page 12 line 01 sorts after page 11 line 99. Rive can give each newer path a larger number and compare the combined values in one operation.

The atomic shader keeps the path number in the high bits of a word. Its low 17 bits store a signed count with a bias. One coverage unit occupies 2,048 steps. Zero is 65,536. A contribution of 0.25 gives 66,048. The range extends from −32 to just below +32. Excessive self-overlap can exceed it.

Source `../rive-runtime/renderer/src/shaders/constants.glsl:439–445`

```glsl
#define FIXED_COVERAGE_PRECISION float(2048)
#define FIXED_COVERAGE_INVERSE_PRECISION float(0.00048828125)
#define FIXED_COVERAGE_ZERO float(1 << 16)
#define FIXED_COVERAGE_ZERO_UINT (1u << 16)
#define FIXED_COVERAGE_ONE (FIXED_COVERAGE_PRECISION + FIXED_COVERAGE_ZERO)
#define FIXED_COVERAGE_BIT_COUNT 17u
#define FIXED_COVERAGE_MASK 0x1ffffu
```

An atomic maximum compares a new value to the stored word, retains the larger value and returns the old one. With increasing path numbers, the first fragment of a new path replaces the previous word. For a stroke with the same number, the maximum already performs the required union.

Source `../rive-runtime/renderer/src/shaders/atomic_draw.glsl:826–831`

```glsl
  uint fixedCoverage = to_fixed(fragmentCoverage);
  uint minCoverageData = (make_uint(v_pathID) << FIXED_COVERAGE_BIT_COUNT) |
                         fixedCoverage;
  uint lastCoverageData = PLS_ATOMIC_MAX(coverageAtomicBuffer, minCoverageData);
  ushort lastPathID = cast_uint_to_ushort(
      lastCoverageData >> FIXED_COVERAGE_BIT_COUNT);
```

For a fill with the same number, the shader compensates for any increase from the maximum. It removes the repeated bias and adds the remaining contribution atomically. For example, a stored count of 0.25 and incoming count of 0.5 give an intermediate maximum of 0.5. The adjustment adds 0.25. The final value is 0.75.

Source `../rive-runtime/renderer/src/shaders/atomic_draw.glsl:844–849`

```glsl
      fixedCoverage += lastCoverageData -
                       max(minCoverageData, lastCoverageData);
      fixedCoverage -= FIXED_COVERAGE_ZERO_UINT; // Only apply the zero bias
                                                 // once.
      PLS_ATOMIC_ADD(coverageAtomicBuffer,
                     fixedCoverage); // Count coverage.
```

A change in path number triggers the color computation for the previous path. This operation is called a resolve. The last path may have no successor. A separate resolve reads the remaining values at `../rive-runtime/renderer/src/shaders/atomic_draw.glsl:1173–1195`. Missing that step can make the final overlay disappear.

## Reproduce a lost edge in one word

Run this standalone Python 3 exercise. It isolates the operations at lines 826–856 of the shader above. All contributions are exact multiples of one coverage step. Path numbers increase. A production implementation must also handle identifier limits, ordering, clipping and the final resolve.

Predict a fill of 0.75 and a stroke of 0.5. With the compensation deliberately omitted, a fill containing only these two fragments loses 0.25. Reversing the correct fill inputs should leave the total unchanged.

```sh
python3 - <<'PY'
def pixel(samples, stroke=False, omit_add=False):
    bias, scale, mask = 65536, 2048, 131071
    word = bias
    for value in samples:
        fixed = bias + round(value * scale)
        incoming = (1 << 17) | fixed
        old = word
        word = max(word, incoming)
        if old >> 17 == 1 and not stroke and not omit_add:
            word += fixed + old - max(incoming, old) - bias
    return ((word & mask) - bias) / scale

a = [.25, .5]
print(pixel(a), pixel(a, stroke=True), pixel(a, omit_add=True))
assert pixel(a) == pixel(a[::-1]) == .75
assert pixel(a, stroke=True) == pixel(a, omit_add=True) == .5
assert pixel([.5, -.5]) == 0
PY
```

A negative winding contribution can cancel a positive one. A maximum alone cannot do that. This sequential model tests the arithmetic. The [backend chapter](13a-backends.md) explains the separate ordering requirement between paths.

## Test a portable implementation

Rive checks the actual storage limits. Its WebGPU implementation requires three fragment-stage storage buffers for the atomic route. They hold color, clip and coverage. The implementation also has separate checks for vertex-stage limits at `../rive-runtime/renderer/src/webgpu/render_context_webgpu_impl.cpp:1966–2001`.

Source `../rive-runtime/renderer/src/webgpu/render_context_webgpu_impl.cpp:2006–2008`

```cpp
  m_platformFeatures
      .supportsAtomicMode = deviceLimitsValid &&
                            deviceLimits.maxStorageBuffersPerShaderStage >= 3;
```

For a first `wgpu` implementation, draw the triangular marker with multisampling and resolve once. Add a test with two translucent paths and a self-crossing shape. Compare individual pixels against the arithmetic above. Test the last shape both alone and under another layer. Introduce packed coverage only after measuring the cost of the simpler method. An atomic operation protects one word. It cannot set the order of independent draws. [The scheduling chapter](13-performance.md) explains the dependencies.

## Next step

Follow [the path geometry](12-paths.md) to see the triangles that produce these fragments. See [compositing](15-compositing.md) for masks and transparency.
