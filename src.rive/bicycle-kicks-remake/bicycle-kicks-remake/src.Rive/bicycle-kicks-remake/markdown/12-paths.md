# Build triangles from curves without losing the outline

Rive spends geometry where it changes the picture. It measures how far a chord can stray from a curve on the screen. It also measures how much the edge of a stroke turns. A second decision controls how to fill large interiors. We follow the native renderer at `../rive-runtime/renderer/src/draw.cpp:991–1121`. [The pixel chapter](11-vector.md) explains the next step.

## Make a curved goal arch with straight sticks

Draw a curved arch. Connect its ends with one straight stick. The gap near the top is large. Put a dot halfway along the curve and use a stick on each side. Both sticks now follow the arch more closely. Keep dividing until the remaining gap is small enough that a viewer cannot distinguish it. A chord is one such straight connection between points on a curve.

Why stop at all? Each extra stick gives the computer more points to store and more pieces to draw. A distant arch might span just ten pixels. The same arch in a close-up might fill the screen. The code below estimates how many pieces the **displayed** curve needs.

## Name the pieces of a path

A path contains instructions called verbs. A move starts a connected part called a contour. A line gives the next point. A cubic Bézier curve adds two control points and an end point. A close connects the end to the start. The controls guide the tangent, which tells you the direction of travel. A control point can lie outside the actual line.

The remake uses a path for each straight burst of light after a shot. The same drawing interface can describe a curved letter. The ball and the players use the separate three-dimensional pipeline in [the shader study](03-shaders.md).

Source `View.luau:20–25`

```luau
    local function line(a:Vector,b:Vector,w:number,c:number)
        path:reset()
        path:moveTo(a)
        path:lineTo(b)
        show(c,w)
    end
```

A stroke has a width. A cap finishes its open end. A join connects adjacent segments. A butt cap stops at the endpoint. A square cap extends beyond it. A round cap draws a semicircular end. These choices can make a contour with only a move visible. A renderer that drops every path with zero segments can lose dots.

Source `../rive-runtime/renderer/src/draw.cpp:940–945`

```cpp
  // Open strokes without any segments still tessellate if they have caps.
  const bool hasOpenContours = !forcedClosed &&
                               rawPath.verbCount(PathVerb::move) >
                                   rawPath.verbCount(PathVerb::close);
  if (hasOpenContours && cap != StrokeCap::butt)
    return false;
```

For a closed empty contour, the check depends on the join. A bevel cuts the corner flat. A miter extends the two edges until they meet. The empty-contour test retains certain non-bevel cases. It means that the renderer must examine the contour. It does not promise a visible result after clipping.

Source `../rive-runtime/renderer/src/draw.cpp:949–955`

```cpp
  const bool hasClosedContours = forcedClosed
                                     ? rawPath.verbCount(PathVerb::move) != 0
                                     : rawPath.verbCount(PathVerb::close) != 0;
  if (hasClosedContours && join != StrokeJoin::bevel)
    return false;

  return true;
```

## Measure the error after scaling

Tessellation replaces a curve or area with simpler pieces for the graphics processing unit. The renderer has two accuracy targets. A parametric sample uses the fraction of travel through the curve equation. A polar sample uses the change in tangent angle. Ordinary curves target one quarter pixel of parametric error. Stroke outsets target one eighth pixel of polar error. Limits protect the renderer from extreme shapes.

Source `../rive-runtime/renderer/include/rive/renderer/gpu.hpp:66–76`

```cpp
// Tessellate in parametric space until each segment is within 1/4 pixel of the
// true curve.
constexpr static int kParametricPrecision = 4;

// Tessellate in polar space until the outset edge is within 1/8 pixel of the
// true stroke.
constexpr static int kPolarPrecision = 8;

// Maximum supported numbers of tessellated segments in a single curve.
constexpr static uint32_t kMaxParametricSegments = 1023;
constexpr static uint32_t kMaxPolarSegments = 1023;
```

For a cubic with points P0 through P3, find two second differences. They measure the change between successive control edges. Transform the differences as vectors. Translation cancels because each set of coefficients sums to zero. Scaling changes the length. The scalar code packs two differences into one four-component value. The four components mean x and y twice.

Source `../rive-runtime/include/rive/math/wangs_formula.hpp:174–185`

```cpp
AI static float cubicPow4(
    const Vec2D pts[],
    float precision,
    const VectorXform& vectorXform = VectorXform())
{
  float4 p01 = simd::load4f(pts);
  float4 p12 = simd::load4f(pts + 1);
  float4 p23 = simd::load4f(pts + 2);
  float4 v = -2.f * p12 + p01 + p23;
  v = vectorXform(v);
  float4 vv = v * v;
  return std::max(vv[0] + vv[1], vv[2] + vv[3]) * lengthTermPow2<3>(precision);
```

Read `P0` as “point zero,” the start of the curve. A pair such as `(0,16)` gives a horizontal position followed by a vertical position. Do the arithmetic once for each coordinate. For the first second difference below, the horizontal calculation is `0 − 2 × 0 + 16 = 16`. The vertical calculation is `0 − 2 × 16 + 16 = −16`. Squaring and adding the components gives `256 + 256 = 512`. The square root asks which positive length multiplied by itself gives 512.

Use these points in pixels to reproduce the calculation at `../rive-runtime/include/rive/math/wangs_formula.hpp:23–47`.

| Quantity | Calculation | Result |
|---|---|---|
| Points | P0, P1, P2, P3 | (0,0), (0,16), (16,16), (16,0) |
| First difference of edges | P0 − 2P1 + P2 | (16,−16) |
| Second difference of edges | P1 − 2P2 + P3 | (−16,−16) |
| Larger length | square root of 512 | about 22.63 |
| Wang estimate | square root of (22.63 × 4 × 3 × 2 ÷ 8) | about 8.24 |
| Required straight pieces | round up | 9 |

Move all four points 400 pixels right. The estimate stays the same. Enlarge the curve by four in both axes. The estimate doubles to about 16.48. Round to 17. Recompute from the original equation, because doubling the rounded count would produce 18.

### Test camera zoom against a stale curve cache

This Python 3 experiment checks the formula above against the actual midpoint deviation of each chord. With nine pieces at the original scale, the largest midpoint deviation should be below a quarter pixel. Keeping those same pieces at four times the scale should exceed the target. Recomputing the count should bring it back below the target.

```sh
python3 - <<'PY'
from math import ceil, dist, sqrt
def error(scale, count):
    def point(t):
        return (scale * 16 * (3*t*t - 2*t*t*t), scale * 48*t*(1-t))
    worst = 0
    for i in range(count):
        a, b = point(i/count), point((i+1)/count)
        chord = [(u+v)/2 for u,v in zip(a,b)]
        worst = max(worst, dist(chord, point((i+.5)/count)))
    return worst

def pieces(scale):
    return ceil(sqrt(3 * scale * sqrt(512)))
for scale, count in [(1, pieces(1)), (4, pieces(1)), (4, pieces(4))]:
    print(scale, count, round(error(scale, count), 3))
assert error(1, 9) < .25 < error(4, 9)
assert error(4, 17) < .25
PY
```

The coordinate function expands the cubic for these four points. The measured distance compares equal parameter values on the chord and the curve. Sampling midpoints can expose a failure but cannot prove a bound everywhere. The second-difference estimate supplies the conservative bound. Reuse an outline when zoom changes, then recheck the tessellation tolerance.

The batch code uses single instruction, multiple data (SIMD) operations. It calculates four curve counts in parallel. Squared lengths and a squared coefficient give the fourth power of the estimate. Two square roots recover the count. One variant uses approximate inverse square roots and can differ by a segment.

Source `../rive-runtime/include/rive/math/wangs_formula.hpp:235–244`

```cpp
#ifdef RIVE_HAS_FAST_INVERSE_SQRT
  // Because sqrt(sqrt(x)) == 1/sqrt(1/sqrt(x)), we can use the fast inverse
  // sqrt for better performance. Very rarely, the estimate can be off by 1
  // segment.
  float4 n = simd::ceil(
      simd::inverseSqrtFast(simd::inverseSqrtFast(segmentCountsPow4)));
#else
  float4 n = simd::ceil(simd::sqrt(simd::sqrt(segmentCountsPow4)));
#endif
  n = simd::clamp(n, float4(1), float4(MaxParametricSegments));
```

```mermaid
flowchart TD
    A[Read endpoints and control points] --> B[Compute second differences]
    B --> C[Apply linear part of the screen transform]
    C --> D[Compute the larger squared length]
    D --> E[Apply the squared precision coefficient]
    E --> F[Take the fourth root and round up]
    F --> G[Clamp the segment count]
    G --> H{Stroke or feather}
    H -->|Yes| I[Add tangent rotation samples and joins]
    H -->|No| J[Add endpoint samples]
    I --> K[Pad to complete patches]
    J --> K
```

## Construct the edge and its joins

A spoke is a position along the outline with direction information. The renderer uses a sequence of spokes to make triangles. A fill can connect edge points to a common point in the contour. This is the midpoint fan. In this route the common point comes from the endpoints. It need not be the center of the bounding rectangle. Signed coverage handles overlapping parts of the fan.

Source `../rive-runtime/renderer/src/draw.cpp:1820–1828`

```cpp
    m_midpointFanContours[contourIdx++] = {
        iter,
        lineCount,
        contourFirstCurveIdx,
        curveIdx,
        contourFirstRotationIdx,
        rotationIdx,
        isStroke() ? Vec2D() : endpointsSum * (1.f / preChopVerbCount),
        closed,
```

A stroke uses the direction at each spoke to find the two edges of the band. For a unit tangent (x,y), a perpendicular vector is (−y,x). For a horizontal line and width 6, the two offsets are (0,3) and (0,−3). Rive can reuse the space for the fan midpoint to store the radius. See `../rive-runtime/renderer/src/draw.cpp:2831–2851`.

If the curve bends tightly, the center line can look smooth while the outer edge still looks angular. Add samples where the tangent rotates. Both sample sequences include the first and last point. Count those two endpoints once. Six parametric segments and three polar segments give seven plus four minus two, or nine spokes before a join. The writer accounts for the shared join boundary too.

Source `../rive-runtime/renderer/src/render_context.cpp:3614–3619`

```cpp
  uint32_t mergedSpokeCount = parametricSegmentCount + polarSegmentCount;
  // -1 because the curve and join share an ending/beginning spoke.
  mergedSpokeCount += joinSegmentCount - 1;
  // Every span has at least 2 spokes (T=0 and T=1). The tessellator never puts
  // a contour's FIRST and LAST boundary flags on the same spoke.
  assert(mergedSpokeCount >= 2);
```

The first count pass records information per contour. The second adds two spokes per line and sums curve counts. Stroke and feather cases call `countStrokeContourSpokes` for additional rotation and join work. A final padding step aligns each contour to a fixed patch size. A patch is a small block of geometry that the renderer can draw with the same triangle pattern.

Source `../rive-runtime/renderer/src/draw.cpp:2114–2119`

```cpp
  for (size_t i = 0; i < contourCount; ++i)
  {
    MidpointFanContourInfo* contour = &m_midpointFanContours[i];
    size_t contourLineCount = contour->endLineIdx - contourFirstLineIdx;
    uint32_t contourSpokeCount = math::lossless_numeric_cast<uint32_t>(
        contourLineCount * 2); // Each line tessellates to 2 spokes.
```

Source `../rive-runtime/renderer/src/draw.cpp:2163–2169`

```cpp
    // Add padding spokes until the number of tessellation spokes in the contour
    // is an exact multiple of kMidpointFanPatchSegmentSpan. This ensures that
    // patch boundaries align with contour boundaries.
    contour->paddingSpokeCount = math::padding_to_align_up<
        kMidpointFanPatchSegmentSpan>(contourSpokeCount);
    contourSpokeCount += contour->paddingSpokeCount;
    assert(contourSpokeCount % kMidpointFanPatchSegmentSpan == 0);
```

The shader finds a spoke by its position in the merged order. With only parametric samples it can divide the index by the segment count. With both kinds it searches for the last parametric sample at or before that position. It then solves for the corresponding tangent direction. See `../rive-runtime/renderer/src/shaders/tessellate_common.glsl:700–831`.

The larger parameter gives the next point in the merged sequence. De Casteljau evaluation repeatedly interpolates adjacent points. In our example at parameter 0.5, the first row is (0,8), (8,16), (16,8). The next row gives (4,12) and (12,12). The final point is (8,12).

Source `../rive-runtime/renderer/src/shaders/tessellate_common.glsl:831–841`

```glsl
      T = max(parametricT, polarT);
    }

    // Evaluate the cubic at T. Use De Casteljau's for its accuracy and
    // stability.
    float2 ab = unchecked_mix(p0, p1, T);
    float2 bc = unchecked_mix(p1, p2, T);
    float2 cd = unchecked_mix(p2, p3, T);
    float2 abc = unchecked_mix(ab, bc, T);
    float2 bcd = unchecked_mix(bc, cd, T);
    tessCoord = unchecked_mix(abc, bcd, T);
```

Use the exact start and end coordinates at a shared seam. Independent approximations from the two sides can leave a visible crack.

Source `../rive-runtime/renderer/src/shaders/tessellate_common.glsl:675–680`

```glsl
    // Tessellated spokes at the beginning and end of the strip use exact
    // endpoints and tangents. This ensures crack-free seaming between
    // instances.
    bool isTan0 = mergedSpokeID < mergedSegmentCount * .5;
    tessCoord = isTan0 ? p0 : p3;
    spokeTangent = isTan0 ? tangents[0] : tangents[1];
```

## Trade processor time for less overdraw

Overdraw means that the renderer visits a pixel multiple times. A large, deeply indented fan can cover the same pixel repeatedly. An interior triangulation builds separate triangles inside the shape. The curved outline still needs its own patches. Rive tests this route only for unfeathered fills without an additional outset or inkbleed coverage.

Source `../rive-runtime/renderer/src/draw.cpp:1074–1077`

```cpp
  if (!paint->getIsStroked() && paint->getFeather() == 0 &&
      coverageType != CoverageType::inkbleed &&
      paint->getAdditionalOutset() == 0.0f)
  {
```

The default controller requires at least 512 × 512 units of transformed area and at most 256 verbs. Its default build allowance is two milliseconds per frame. Zero disables eligibility. Infinity leaves the area and verb guards in control. See `../rive-runtime/renderer/include/rive/renderer/triangulation_controller.hpp:15–38`.

Source `../rive-runtime/renderer/include/rive/renderer/triangulation_controller.hpp:73–76`

```cpp
  bool isEligible(float area, size_t verbCount) const
  {
    return m_thresholds.frameBudgetMs > 0 && area >= m_thresholds.minArea &&
           verbCount <= m_thresholds.maxVerbs;
```

For an eligible shape, Rive checks the cache before asking for more build time. A cache miss has a score equal to transformed area divided by the verb count times its base-two logarithm. A 600 × 600 bound with 64 verbs has a score of 937.5. The initial score threshold is 1. A new build still needs available time. The checks appear at `../rive-runtime/renderer/src/draw.cpp:1082–1098`.

Source `../rive-runtime/renderer/src/triangulation_controller.cpp:34–40`

```cpp
  assert(verbCount > 1);
  const float n = static_cast<float>(verbCount);
  const float score = area / (n * std::log2(n));
  if (score > m_scoreThreshold)
  {
    m_frameMinAdmittedScore = std::min(m_frameMinAdmittedScore, score);
    return true;
```

```mermaid
flowchart TD
    A[Visible path] --> B{Plain fill and eligible size}
    B -->|No| C[Midpoint fan]
    B -->|Yes| D{Matching persistent geometry}
    D -->|Yes| E[Reuse interior triangulation]
    D -->|No| F{Controller admits this build}
    F -->|No| C
    F -->|Yes| G{First request for this mutation}
    G -->|Yes| H[Build in frame memory]
    G -->|No| I[Build and retain in path memory]
    H --> J[Use result if available]
    I --> J
    J --> L{Triangulator available?}
    L -->|Yes| K[Interior triangles and curve patches]
    L -->|No| C
    E --> K
```

**Key insight.** The first request for a shape buys a temporary triangulation. A second request with the same geometry justifies longer storage. An outline that changes every frame avoids retaining a mesh that nobody reuses.

Source `../rive-runtime/renderer/src/rive_render_path.cpp:219–223`

```cpp
    m_triangulatorFirstSightingMutationID = mutationID;
    return perFrameAllocator.make<GrInnerFanTriangulator>(
        m_rawPath,
        getBounds(),
        &perFrameAllocator);
```

Source `../rive-runtime/renderer/src/rive_render_path.cpp:237–243`

```cpp
    m_cachedTriangulator = m_triangulatorAllocator
                               ->make<GrInnerFanTriangulator>(
                                   m_rawPath,
                                   getBounds(),
                                   m_triangulatorAllocator.get());
    m_cachedTriangulatorMutationID = mutationID;
    return m_cachedTriangulator;
```

A changed mutation identifier invalidates the retained triangulation. Translation and scaling can reuse the local geometry. A negative determinant means a reflection reversed orientation. The renderer adjusts triangle order and winding for the draw at `../rive-runtime/renderer/src/draw.cpp:2244–2252`.

The controller smooths measured time with weight 0.1 for the newest frame. It adjusts the score threshold when the ratio falls below 0.95 or rises above 1.05. A single build can run past the allowance. The next admission check limits further work. See `../rive-runtime/renderer/src/triangulation_controller.cpp:49–102`.

### Distinguish a clip from the paint it constrains

At `../rive-runtime/renderer/src/draw.cpp:890–902` a clip update can use depth and stencil coverage even in an inkbleed frame. The exclusion at lines 1064–1077 checks the draw's coverage type. A large plain clip can still qualify for interior triangulation. Look at the draw before deciding that every path in a frame must take the same route. At lines 1113–1122 a missing triangulator takes the fan route. A rejected optimization still leaves a way to draw the shape.

## Port the smallest useful version

For a first `wgpu` version, flatten one cubic at the measured count. Draw the band with paired vertices and cap geometry. Use the worked nine-segment curve as a test. Compare exact endpoint positions across adjoining curves. Test a mirrored shape with a hole. Keep measurements for build time and pixel overdraw separate. Add retained interiors when large repeated shapes justify the work.

## Next step

Read [how Rive schedules those draws](13-performance.md) and [how the same paths carry letters](14-text.md).
