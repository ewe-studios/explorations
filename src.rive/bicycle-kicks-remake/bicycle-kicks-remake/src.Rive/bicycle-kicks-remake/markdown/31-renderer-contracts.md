# What a Rive renderer promises to draw

Imagine asking a friend to draw the score above a football pitch. You hand over a picture of the field, trace a badge with your finger and choose gold paint. You want the badge on the left, with the score inside its edges. You can explain all of that without knowing whether your friend has pencils or a printer.

Rive separates the same jobs. A **path** describes a shape. **Paint** supplies its appearance. A **renderer** places it on a destination. A **factory** makes objects that work with a particular drawing system. The agreement about which requests each object accepts is its contract.

In the remake, `Field.luau:106–107` finishes the stadium pass and sends an image to the renderer. `View.luau:123–137` adds cards and text. The public renderer sees a picture of a football field. The stadium program has already worked out which boot hides which blade of grass.

Read [the vector edge walkthrough](11-vector.md) for how one shape reaches pixels. Use [the wgpu port](20-port.md) to design another host. Here we follow the boundary between the two. All C++ paths below are relative to `../rive-runtime`.

## Read the interface as a set of promises

In C++, `virtual` lets the concrete object choose the implementation. A declaration ending in `= 0` requires an implementation before a class can be instantiated. Empty braces `{}` give a method a body that does nothing. The distinction determines how to test a new renderer.

Source `include/rive/renderer.hpp:341–349`

```cpp
  virtual ~Renderer() {}
  virtual void save() = 0;
  virtual void restore() = 0;
  virtual void transform(const Mat2D& transform) = 0;
  virtual void drawPath(RenderPath* path, RenderPaint* paint) = 0;
  virtual void clipPath(RenderPath* path) = 0;

  // Not implementable on some backends so default to nothing
  virtual void clipStroke(RenderPath*, const StrokeParams&) {}
```

A drawing request returns no status here. A renderer can implement a required method by skipping the drawing. Test observable output when a feature matters. For instance, paint a red square through a narrow stroke clip. If the full square appears, the clip may have used this empty default.

```mermaid
flowchart TD
    F[Factory creates matching resources] --> P[Path and paint]
    F --> I[Image and sampler]
    F --> B[Vertex, texture coordinate and index buffers]
    P --> D[drawPath]
    I --> A[drawImage]
    I --> M[drawImageMesh]
    B --> M
    S[Saved transform, opacity and clip] --> R[Concrete renderer]
    D --> R
    A --> R
    M --> R
    R --> N[Native draw queue]
    R --> Q[Deferred commands for replay]
    R --> V[SVG output where supported]
```

The last three arrows are alternatives. Keep the corresponding factory and renderer together. The native drawing path checks resource types at `renderer/src/rive_renderer.cpp:254–258`. Other helpers use direct casts. A common base class alone does not make resources interchangeable.

The resource classes in `include/rive/renderer.hpp:71–336` use reference counting. A value such as `rcp<RenderBuffer>` can retain the object while work waits. A pointer such as `RenderPaint*` carries no ownership guarantee by itself. The renderer has a virtual destructor. This allows destruction through its base type. [Recording and ownership](13b-threading.md) explains why a queued draw can outlive the call that created it.

## Put the badge where you want it

A position has two numbers. The first measures distance to the right and the second measures distance down in the usual artboard coordinates. An affine transform combines a turn, stretch, shift or slant. Six numbers describe the two new axes and the new origin.

For a point `(x,y)` the transformed horizontal position is `xx × x + yx × y + tx`. The vertical position is `xy × x + yy × y + ty`. To move ten places right, change `tx` to ten in an identity matrix. Identity means that all points initially stay where they are.

Source `src/renderer.cpp:89–97`

```cpp
void Renderer::translate(float tx, float ty)
{
  this->transform(Mat2D(1, 0, 0, 1, tx, ty));
}

void Renderer::scale(float sx, float sy)
{
  this->transform(Mat2D(sx, 0, 0, sy, 0, 0));
}
```

`rotate(radians)` supplies sine and cosine at lines 99–104. Half a turn is π radians. The native renderer multiplies the current matrix on the right by the new one.

Source `renderer/src/rive_renderer.cpp:209–212`

```cpp
void RiveRenderer::transform(const Mat2D& matrix)
{
  m_renderStateStack.back().matrix = m_renderStateStack.back().matrix * matrix;
}
```

Starting from identity, call translate by ten and then scale by two. A point at x = 3 reaches 16. The scale acts on the point before the translation. Reverse the calls and the point reaches 26. Use this small test to find a matrix multiplication error before drawing a whole pitch.

### Fit the game into a window

`computeAlignment` returns a matrix. `align` applies it through `transform`. Each rectangle is an axis-aligned bounding box with left, top, right and bottom coordinates. The alignment chooses corresponding anchors on both boxes. Along each axis, −1 selects the beginning, zero the middle and +1 the end.

Source `src/renderer.cpp:79–86`

```cpp
  Mat2D translation;
  translation[4] = frame.left() + frame.width() * 0.5f +
                   (alignment.x() * frame.width() * 0.5f);
  translation[5] = frame.top() + frame.height() * 0.5f +
                   (alignment.y() * frame.height() * 0.5f);

  return translation * Mat2D::fromScale(scaleX, scaleY) *
         Mat2D::fromTranslate(x, y);
```

Read the product from right to left. Move the content anchor to zero. Scale. Move zero to the destination anchor. For 1280 by 720 inside 1600 by 1000, the width ratio is 1.25 and the height ratio is about 1.389. The switch at `src/renderer.cpp:23–77` chooses among eight policies.

| Fit | Scale rule | Effect with centered content |
| --- | --- | --- |
| `fill` | Each axis takes its own ratio | A circle becomes taller |
| `contain` | Smaller ratio on both axes | 50 units spare above and below |
| `cover` | Larger ratio on both axes | About 88.89 units extend past each side |
| `fitWidth` | Width ratio on both axes | Same result as contain here |
| `fitHeight` | Height ratio on both axes | Same result as cover here |
| `none` | One on both axes | 160 spare on each side and 140 vertically per side |
| `scaleDown` | Smaller of one and the contain ratio | No enlargement here |
| `layout` | Supplied scale factor, default one | Caller controls both axes |

Reject zero content dimensions before a division. `align` does not install a clip. A cover fit can paint beyond the frame unless the host constrains it.

### Save and recover the drawing state

`save` copies the current native state. `restore` pops it. Balance them even when a resource fails. The native debug assertions at `renderer/src/rive_renderer.cpp:161–176` require a previous state. A restore changes future operations. It cannot erase pixels already painted.

`modulateOpacity` multiplies the accumulated amount and floors it at zero in the native implementation. Two factors of 0.5 and 0.2 leave 0.1. Keep each input between zero and one. Lines 214–219 do not clamp the upper bound there. `modulateColor` multiplies color channels or replaces the accumulated tint when `replace` is true. A saved outer tint returns on restore.

Source `renderer/include/rive/renderer/rive_renderer.hpp:78–88`

```cpp
  bool currentTransform(Mat2D* out) const override
  {
    *out = m_renderStateStack.back().matrix;
    return true;
  }

  bool currentModulatedOpacity(float* out) const override
  {
    *out = m_renderStateStack.back().modulatedOpacity;
    return true;
  }
```

The base queries at `include/rive/renderer.hpp:430–442` return false and leave the output untouched. Check the result before using it. A fresh native renderer can also receive `copyClipTo` and `copyColorModulationTo`. The clip helper requires the same context and a destination without a clip. Reapply transform and opacity separately. Copying only the transform can make a faded child appear fully bright.

## Build a path and decide which side is inside

Source `include/rive/command_path.hpp:37–44`

```cpp
  void addRect(float x, float y, float width, float height)
  {
    moveTo(x, y);
    lineTo(x + width, y);
    lineTo(x + width, y + height);
    lineTo(x, y + height);
    close();
  }
```

`moveTo` puts down the pencil. `lineTo` draws a straight segment. `cubicTo` supplies two control points and a destination. `close` returns to the contour start. The helpers `move`, `line` and `cubic` take point objects. `rewind` starts the path over. `renderPath()` exposes the concrete render path through mutable and read-only forms.

`fillRule` chooses the inside test. At `include/rive/math/path_types.hpp:13–18` the options are `nonZero`, `evenOdd` and `clockwise`. Trace the same square clockwise twice. The first rule keeps its center because the signed crossing count is nonzero. The second removes the center because two is even. Clockwise filling depends on winding direction. Mirroring can reverse that direction. Check a hole and a mirrored shape when porting.

Prefer `Factory::makeRenderPath(rawPath, fillRule)` for a completed outline. The factory may take the backing arrays. Treat the input as consumed. The mutable `makeEmptyRenderPath` route is marked deprecated at `include/rive/factory.hpp:89–98`.

**Key insight.** Two public names that sound like the same operation can reach different functions. Inspect the call itself.

Source `include/rive/renderer.hpp:309–317`

```cpp
  void addPath(CommandPath* path, const Mat2D& transform) override
  {
    addRenderPath(path->renderPath(), transform);
  }

  void addPathBackwards(CommandPath* path, const Mat2D& transform)
  {
    addRenderPath(path->renderPath(), transform);
  }
```

Both wrappers call the forward hook in this checkout. The separate virtual `addRenderPathBackwards` defaults to an empty body. The native override calls the reverse operation at `renderer/src/rive_render_path.cpp:111–126`. When a hole depends on opposite winding, compare those entry points on an asymmetric outline. A symmetric silhouette can hide the mistake.

Native append operations mark cached geometry dirty. The transformed versions prune segments that collapse under the new matrix. `addRawPath` expects valid input with no zero-length segments and converts to cubics in the native path. For scripted input, use the protective copy.

Source `src/renderer.cpp:229–234`

```cpp
void RenderPath::addUntrustedRawPath(const RawPath& path)
{
  RawPath sanitized(path);
  sanitized.pruneEmptySegments();
  addRawPath(sanitized);
}
```

This removes empty segments. It provides no general guarantee about nonfinite coordinates or the size of an untrusted file. Validate those separately.

## Choose paint, edges and color sources

A fill colors the inside. A stroke follows the edge. `RenderPaint::stroke` sets the style and every stroke setting together. Its defaults come from `include/rive/renderer.hpp:42–55`.

Source `include/rive/renderer.hpp:210–217`

```cpp
  void stroke(const StrokeParams& params)
  {
    style(RenderPaintStyle::stroke);
    thickness(params.thickness);
    join(params.join);
    cap(params.cap);
    strokePosition(params.position);
  }
```

| Setting | Meaning | Native behavior |
| --- | --- | --- |
| `style` | Fill or stroke | Starts as fill |
| `thickness` | Width across the stroke | Default one, stores absolute value |
| `join` | Corner treatment | Miter extends edges, bevel cuts, round curves |
| `cap` | Open end | Butt stops, square extends, round curves |
| `strokePosition` | Band relative to outline | Center by default, inside or outside optional |
| `feather` | Soften the boundary | Absolute amount, forces round joins and caps when nonzero |
| `inkbleed` | Screen-space expansion setting | Byte 255 describes half a pixel |
| `invalidateStroke` | Let a renderer invalidate saved stroke work | Empty native implementation here |

See `renderer/include/rive/renderer/rive_render_paint.hpp:37–75,91–105,128–150`. Stroke parameter equality uses a byte comparison at `include/rive/renderer.hpp:49–54`. It tests exact representation. Positive and negative floating-point zero can compare differently here.

The base implementations of `strokePosition`, `feather`, `inkbleed`, `additiveness` and `modulatedImage` can silently ignore the request. A generic renderer has no universal image-blur operation in this header. Feather softens shape edges. Image filtering chooses how to sample a picture. The goal blur in [the effects chapter](19-effects.md) runs in a separate shader.

### Check what a setter replaces

`color` takes a packed 32-bit color. Read `0x80ff0000` as alpha 128, red 255, green zero and blue zero. The order follows `src/shapes/paint/color.cpp:9–22`. Alpha 128 out of 255 gives roughly half opacity.

Source `renderer/src/rive_render_paint.cpp:22–27`

```cpp
void RiveRenderPaint::color(ColorInt color)
{
  m_data.m_paintType = gpu::PaintType::solidColor;
  m_data.m_simpleValue.color = color;
  m_data.m_gradient.reset();
}
```

`shader` sets a gradient and resets the stored simple color to opaque black. A null shader selects solid color. `modulatedImage` stores an additional texture, sampler and matrix. Passing a null image clears that texture. Changing the color alone does not clear it. When reusing a paint for a plain badge after a textured one, clear image modulation explicitly. See lines 29–66.

A `RenderShader` is an immutable, shareable color source here. The native paint casts it to the gradient implementation. The custom stadium program belongs to a different interface. `shaderTransform` stores the inverse of the supplied matrix, with identity as a fallback when inversion fails. Inverse mapping answers which position in the gradient supplies the color for this destination point.

### Spend gradient samples where the color changes

`Factory::makeLinearGradient` uses two endpoints. `makeRadialGradient` uses a center and radius. `makeAngularGradient` varies around a turn. Each takes parallel arrays of colors and stop positions. A stop is the location where a particular color is requested. The default angular implementation at `include/rive/factory.hpp:68–86` falls back to a linear gradient with at most one stop. The native factory implements all three at `renderer/src/rive_render_factory.cpp:13–43`.

Source `renderer/src/gradient.cpp:28–36`

```cpp
  for (size_t i = 1; i < count; ++i)
  {
    // Stops must be ordered.
    if (!(stops[i - 1] <= stops[i]))
    {
      return false;
    }
  }
  return true;
```

Lines 15–37 also reject zero stops and values outside zero through one. The comparison rejects a value that is not a number. Equal neighboring stops pass. The constructors return null on invalid stops. Handle that outcome before assigning the shader.

For a horizontal gradient from 0 to 100 with stops at 0.25, 0.5 and 0.75, the color changes only from 25 to 75. Lines 58–97 tighten the endpoints and remap the stops to 0, 0.5 and 1. This uses the whole ramp texture for the changing interval. A near-zero span skips the division. Radial gradients can similarly shrink a radius of 80 to 60 for a last stop of 0.75. They keep the center fixed. Angular gradients copy the validated stops. [Gradient allocation](13-performance.md) explains the wrap seam and shared ramps.

### Combine the source with the destination

`blendMode` selects how the source changes the existing pixel. `include/rive/shapes/paint/blend_mode.hpp:8–48` lists source-over and additive, then screen, overlay, darken, lighten, color dodge, color burn, hard light, soft light, difference, exclusion, multiply, hue, saturation, color and luminosity. The numeric values have gaps. Preserve the declared values in a recording.

Source `include/rive/shapes/paint/blend_mode.hpp:36–39`

```cpp
inline float additivenessFor(BlendMode mode, uint8_t additiveAmount)
{
  return mode == BlendMode::additive ? additiveAmount / 255.0f : 0.0f;
}
```

The native renderer folds the additive mode into source-over and carries the amount separately. A zero amount should behave as ordinary source-over. Passing only the additive enum can lose the intended strength. The extended image overloads in the base class forward to the simpler signatures and discard the extra additiveness argument. A subclass must override the extended operations to use that argument.

`RiveRenderPaint::getIsOpaque` at `renderer/src/rive_render_paint.cpp:84–114` refuses to assume opacity for feathered, additive, image-modulated or non-source-over paint. A fully opaque solid or gradient can qualify. The conservative rule matters because an optimization that skips reading the destination can erase a player behind a translucent badge.

## Follow a stroke through clipping and rejection

`clipPath` intersects subsequent work with a filled region. A supported rectangle can take a specialized route at `renderer/src/rive_renderer.cpp:527–551`. `clipStroke` restricts work to the painted band. An empty stroke or an inside stroke without a fillable region empties the clip at lines 553–582. Use a save and restore pair to keep a local clip from swallowing the score.

Reusing a clip saves work only if its definition still matches. The private comparison checks for a stroke on both sides and compares any stroke settings. It then checks the remaining inputs.

Source `renderer/src/rive_renderer.cpp:145–148`

```cpp
  return matrix_ == matrix &&
         path_->getRawPathMutationID() == rawPathMutationID &&
         path_->getFillRule() == fillRule && feather == feather_ &&
         forceClosed == forceClosed_;
```

The mutation identifier changes with the path contents. Try reusing one path object and moving a corner between draws. A cache keyed only by the address can show the old clip. Repeat with an unchanged path under a translated matrix. A key that ignores placement also fails. Keeping the two tests separate tells you which part of the key was missing.

For an inside stroke four units wide, imagine an eight-unit centered band. Half lies inside. Keeping just that half produces the requested width.

Source `renderer/src/rive_renderer.cpp:296–300`

```cpp
    AutoSaveRestore autoSaveRestore(this);

    auto stroke = paint->getStrokeParams();
    stroke.thickness *= 2.0f;
    stroke.position = StrokePosition::center;
```

Without feathering the native renderer clips by the doubled stroke and paints the fill or its inverse. Outside strokes can receive an extra texel of expansion to hide a seam. With feathering it clips by the region and draws the doubled stroke. The reversal lets the stroke retain its soft edge. See lines 302–386.

```mermaid
flowchart TD
    A[Native drawPath] --> B{Valid geometry, paint, clip and transform?}
    B -->|No| X[Skip]
    B -->|Yes| C{Inside or outside stroke?}
    C -->|Yes| D[Scope clip and resubmit adjusted paint]
    C -->|No| E{Image paint needs fallback?}
    E -->|Yes| F[Queue image rectangle with required clip]
    E -->|No| G{Feathered fill?}
    G -->|No| H[Create path draw]
    G -->|Yes| I{Clockwise or override?}
    I -->|No| X
    I -->|Yes| J[Soften if projected feather exceeds one]
    J --> H
    H --> K[Clip and attempt queue insertion]
```

Lines 254–291 reject empty geometry, disabled styles, invalid thickness or feather, empty clips and collapsed transforms. Lines 229–238 compare the two products in the determinant using double precision. A collapsed rectangle has zero area. Sending it onward can leave a thin rounding artifact.

At lines 391–478 an unsupported image paint can become a clipped image rectangle. At lines 481–519 ordinary feathered fills require clockwise winding or a frame override. A softened copy can become empty and leave early. Finally `clipAndPushDraw` at lines 1103–1155 skips missing or offscreen draws. It retries once with a fresh logical list when storage fails. A second failure reports excessive complexity.

## Give a picture a size and a sampling rule

`RenderImage` exposes `width`, `height` and `uvTransform`. The last maps texture coordinates, often named u and v. The default dimensions start at zero. WebAssembly and test builds enable the asynchronous delegate interface at `include/rive/renderer.hpp:220–259`. Register with `addDelegate`, remove before teardown with `removeDelegate` and expect `decodedAsync` on completion. The callback loop at `src/renderer.cpp:207–224` runs under a lock. Its comment prohibits binding or unbinding there.

Tools builds also expose `hideSize`, `revealSize`, `sizeHidden` and `revealGeneration` at lines 261–297 of the header. Hiding stores the original dimensions once and reports zero. Revealing restores them and increments a shared generation counter. This lets a preview expose a premature layout calculation. In the remake `Field.luau:81–90` waits for both paintings before creating the binding group.

`ImageSampler` answers two questions. What color lies beyond the edge? How do we sample between pixels? Clamp holds the edge. Repeat starts over. Mirror reverses alternate copies. At u = 1.25 the corresponding coordinates are 1, 0.25 and 0.75. Nearest chooses one texel. Bilinear blends neighboring texels. A texel is one stored picture sample.

Source `include/rive/shapes/paint/image_sampler.hpp:39–47`

```cpp
  static constexpr uint8_t makeKey(
      ImageFilter filter,
      ImageWrap wrapX,
      ImageWrap wrapY)
  {
    return uint8_t(
        int(wrapX) + (int(wrapY) * ImageWrapCount) +
        (int(filter) * ImageWrapCount * ImageWrapCount));
  }
```

There are three horizontal choices, three vertical choices and two filters. Eighteen combinations fit in an array. `LinearClamp` selects the default key zero. `LinearWrap` repeats both axes and gives key four. The shorter `makeKey` repeats one wrap setting across both axes. Equality checks both wraps and the filter. `asKey` encodes the object. `SamplerFromKey` calls `GetWrapXOptionFromKey`, `GetWrapYOptionFromKey` and `GetFilterOptionFromKey` at `include/rive/shapes/paint/image_sampler.hpp:77–103`. The constants `BilinearClampImageSamplerKey` and `BilinearRepeatImageSamplerKey` name the two common cases. Reject keys above 17 before decoding external data.

Try this round trip. The percent sign means remainder. Two slashes mean division rounded down.

```python
seen = set()
for x in range(3):
    for y in range(3):
        for filtering in range(2):
            key = x + 3*y + 9*filtering
            assert (key % 3, (key//3) % 3, key//9) == (x, y, filtering)
            seen.add(key)
assert seen == set(range(18))
```

`RiveRenderer::drawImage` at `renderer/src/rive_renderer.cpp:832–919` skips a missing texture or collapsed transform. It temporarily scales a unit square by the image dimensions. A frame that supports image paints reuses a rectangular path. Otherwise it queues an image rectangle. The two branches apply inherited opacity at different points. Applying it twice would reduce a half-opacity image to one quarter.

## Bend the picture with a mesh

Treat a picture as a sticker on four movable corners. Give each corner a screen position and a pair of texture coordinates. Two triangles can share the diagonal. The positions determine where the sticker lands. The texture coordinates determine which part of the picture stretches across it.

`drawImageMesh` receives the image, sampler, three buffers, vertex count, index count, blend mode and opacity. The longer overload adds additiveness. The ordinary four-corner example needs these logical sizes.

| Buffer | Example contents | Bytes |
| --- | --- | ---: |
| Positions | Four pairs of 32-bit floats | 32 |
| Texture coordinates | Four pairs of 32-bit floats | 32 |
| Indices | Six unsigned 16-bit values, 0 1 2 0 2 3 | 12 |

`RenderBuffer::type` distinguishes vertex and index storage. `flags` reports the mapping promise. `sizeInBytes` measures bytes, while the drawing function takes element counts. Use `none` for updates and `mappedOnceAtInitialization` for a single initial map. `src/shapes/mesh.cpp:125–163` shows a real caller checking allocation and mapping before writing transformed coordinates.

Source `src/renderer.cpp:117–127`

```cpp
void* RenderBuffer::map()
{
  assert(
      m_mapCount == 0 || !enums::is_flag_set(
                             m_flags,
                             RenderBufferFlags::mappedOnceAtInitialization));
  assert(m_mapCount == m_unmapCount);
  RIVE_DEBUG_CODE(++m_mapCount;)
  m_dirty = true;
  return onMap();
}
```

Mapping asks for writable memory. Pair successful writes with `unmap`. The protected `onMap` and `onUnmap` hooks implement storage. `checkAndResetDirty` reports whether a map occurred since the last check. Its assertion requires balanced calls. These debug checks are no substitute for validating external sizes.

The WebGPU implementation at `renderer/src/webgpu/render_context_webgpu_impl.cpp:2600–2656` obtains a mapped range directly for an initial upload. For changing data it rotates through buffers, stages the bytes and writes whole words through the queue. Padding allows a six-byte triangle index array to travel in eight bytes. Keep its logical index count at three.

The native mesh path at `renderer/src/rive_renderer.cpp:946–1007` checks texture availability and transform collapse. It asserts that buffers exist and skips an empty clip. It supplies `indexCount` and conservative full-screen bounds to the queued object. Check each index against `vertexCount` before submitting. This function does not scan the caller's index array for you. Full-screen bounds can also limit opportunities to reorder independent draws.

### Repeat the mesh with different positions

Source `include/rive/renderer.hpp:110–117`

```cpp
struct ImageMeshInstanceData
{
  Mat2D transform;
  Vec2D uvTranslate = {0.0f, 0.0f};
  Vec2D uvScale = {1.0f, 1.0f};
  float opacity = 1.0f;
  float additiveness = 0.0f;
};
```

`ImageMeshInstances` keeps a vector of these records. Read `count` and `instanceData` without editing. `edit()` opens the existing range. `edit(count)` resizes it and retains surviving elements. Discard earlier views after resizing. `endEdit` invokes `onEndEdit`. Debug builds expose `isEditing` and `editCount`. See `include/rive/renderer.hpp:119–156` and `src/renderer.cpp:136–158`.

`drawImageMeshInstanced` has no arbitrary blend-mode parameter. Test two copies of a two-color texture, each meant to display a different half. Overlap the copies slightly and give the second one half opacity.

| Route | Predicted result and cost |
| --- | --- |
| Base fallback, `src/renderer.cpp:160–194` | One call per copy under save and restore. Per-instance texture transforms disappear. Both copies can sample the same region. |
| Native atomic mode, `renderer/src/rive_renderer.cpp:1051–1079` | Separate draws preserve texture offsets and scales. This permits ordering barriers for overlapping copies. |
| Other native modes, lines 1080–1099 | One queued instanced object retains per-copy data. Delaying color conversion preserves opacity precision. |

At `renderer/src/gpu.cpp:1667–1670` the first two components hold translation and the last two hold scale. The vertex shader multiplies by the last pair before adding the first. The atomic version uses the same order at `renderer/src/shaders/atomic_draw.glsl:422–423`.

Source `renderer/src/shaders/draw_image_mesh.vert:87–88`

```glsl
  v_imageTexCoord = @a_texCoord * @a_imageMeshUVTransform.zw +
                    @a_imageMeshUVTransform.xy;
```

Test a sprite sheet with a red left half and a blue right half. For local texture coordinate `u = 0.5`, set both horizontal scales to 0.5 and use horizontal translations 0 and 0.5. Under the scale-then-translate convention the centers land at 0.25 and 0.75. Both are far from the seam. A test at the seam would leave the result sensitive to filtering.

A null instance collection produces no drawing. The native implementation also exits for an empty collection. If both copies show the same half, inspect the selected implementation before changing the texture. If the overlap changes when the order reverses, inspect the intended source-over order before treating that difference as a bug.

## Compare actual implementations

| Renderer | What the implementation does | A revealing test |
| --- | --- | --- |
| `RiveRenderer` | Queues native work and reports the current transform and opacity. See `renderer/include/rive/renderer/rive_renderer.hpp:75–98`. | Draw an image under nested opacity and a rotated clip. |
| `DeferredRenderer` | Records commands and mirrors the transform for sizing decisions. It inherits the base opacity query. See `renderer/include/rive/renderer/cmd/deferred_render_factory.hpp:545–560,647–705`. | Query both values after modulation. Recorded opacity can affect replay even when the query returns false. |
| `WebWorkerRenderer` | Forwards calls when a target exists. With no target, the state queries fail. See `renderer/include/rive/renderer/cmd/web_worker_renderer.hpp:217–255,356–376`. | Check the target before blaming a missing draw on clipping. |
| `SVGRenderer` | Writes vector output and can embed a rectangular image. The mesh implementation warns once and skips it. See `utils/svg_renderer.cpp:347–400`. | Compare a flat sticker with a bent one. |
| `NoOpRenderer` | Accepts the calls with empty implementations. See `include/utils/no_op_renderer.hpp:13–44`. | Exercise a caller that only needs to traverse a scene. Pixel output needs a different renderer. |

The deferred route illustrates why asset identity matters. A canvas image can acquire a registered identifier. A foreign image without one is skipped.

Source `renderer/include/rive/renderer/cmd/deferred_render_factory.hpp:683–694`

```cpp
    RenderHandle id = idOfImage(image);
    if (id == kInvalidRenderHandle && m_canvases)
    {
      id = m_canvases->imageDrawId(const_cast<RenderImage*>(image));
    }
    if (id == kInvalidRenderHandle)
    {
      // Foreign image is dropped at replay anyway, skip recording.
      warnForeign("drawImage");
      return;
    }
```

For a new port, start with a saved translation, a filled rectangle, a clipped image and a restore. Check paint replacement and the eighteen sampler combinations next. Then test two overlapping image instances and a missing texture. Keep separate records of calls made, resources accepted and pixels produced. Those three records distinguish a missing feature from a drawing that was rejected or clipped.

Continue with [clip composition](15-compositing.md) for the pixel arithmetic and [the backend comparison](13a-backends.md) for the cost of enforcing draw order.
