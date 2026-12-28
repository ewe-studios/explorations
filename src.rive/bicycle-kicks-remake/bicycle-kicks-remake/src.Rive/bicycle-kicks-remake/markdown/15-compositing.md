# How a rendered field, a clipped label and a flash share one pixel

Start with the editable field pass. A render pass is a group of commands that writes to a set of images. This one stores color and lets the device discard depth. Depth recorded which visible surface was closest during the pass.

Source `Field.luau:94–97`

```luau
    local pass:GPURenderPass=f.target:beginRenderPass({
        color={{loadOp='clear',storeOp='store',clearColor={.04,.09,.14,1}}},
        depthStencil={view=f.depthView,depthLoadOp='clear',depthClearValue=1,depthStoreOp='discard'},
    })
```

The next operation gives Rive the field as one image. Bilinear filtering interpolates neighboring texels. Clamping keeps samples near an edge from wrapping to the opposite edge. The final arguments select source-over blending and full opacity.

Source `Field.luau:106–107`

```luau
    pass:finish()
    r:drawImage(f.target.image,ImageSampler('clamp','clamp','bilinear'),'srcOver',1)
```

`View.luau` calls `Field.draw` on line 57 and draws the score labels on lines 133–134. A score digit can cover a player even if the player stood very close to the camera. The label has no player depth to compare against. To put a marker behind a goalpost, draw it within a pass that knows the depth, or provide a separate visibility mask.

This distinction matters for the original game investigation. The excerpts establish the remake's composition order. The runtime offers several ways to combine content. They cannot prove which branch ran on a particular device during the recording.

## Cut a window in a sheet of paper

Lay a sheet with a circular hole over a photograph. Paint a stripe across it. When you lift the sheet, only the part inside the circle reaches the photograph. This is a clip. Now paint the stripe on clear film and lay a partly transparent image over it to control how much shows through. This is a mask. Both can restrict what you see. A mask can vary from fully hidden to fully visible across the whole picture.

At a soft edge, imagine ten tiny equal strips inside one pixel. If four strips receive paint, the covered fraction is `4/10 = 0.4`. A second identical window leaves those same four strips visible. A second sheet that transmits 40 percent of the light instead leaves `0.4 × 0.4 = 0.16` of the original light. Keep those two predictions in mind when reading the shader.

## Save a coordinate system and a clip

A **clip** restricts where a subsequent draw can change the destination. The renderer keeps the current settings on top of a stack. Saving copies those settings. Restoring pops them. The assertions catch a missing save or an inconsistent clip stack in a debug build.

Source `../rive-runtime/renderer/src/rive_renderer.cpp:161–176`

```cpp
void RiveRenderer::save()
{
  // Copy the back of the stack before pushing, in case the vector grows and
  // invalidates the reference.
  RenderState copy = m_renderStateStack.back();
  m_renderStateStack.push_back(copy);
}

void RiveRenderer::restore()
{
  assert(m_renderStateStack.size() >= 2);
  assert(
      m_renderStateStack.back().clipStackHeight >=
      (++m_renderStateStack.rbegin())->clipStackHeight);
  m_renderStateStack.pop_back();
}
```

The [label example](14-text.md) saves state before moving its origin. If the script forgets to restore that state, the next label can inherit the translation. The pixels already drawn remain in the target. An isolated group needs its own storage if we want to change the combined image later.

An empty clip hides all subsequent draws at that stack level. For an ordinary filled clip, the renderer checks whether the path can enclose an area. One open line with no area cannot act as a filled window.

Source `../rive-runtime/renderer/src/rive_renderer.cpp:527–536`

```cpp
  if (m_renderStateStack.back().overallClipPixelBounds.empty())
  {
    return;
  }

  if (gpu::PathDraw::fillTessellatesEmpty(path->getRawPath()))
  {
    m_renderStateStack.back().overallClipPixelBounds = {};
    return;
  }
```

An axis-aligned bounding box has sides parallel to the local axes. A matching rectangular path can take a specialized route. The runtime also checks whether the frame supports it. Compatible rectangles can collapse into one intersection. Other contours use the general path machinery.

Source `../rive-runtime/renderer/src/rive_renderer.cpp:538–550`

```cpp
  // First try to handle axis-aligned rectangles using the "ENABLE_CLIP_RECT"
  // shader feature. Multiple axis-aligned rectangles can be intersected into
  // a single rectangle if their matrices are compatible.
  AABB clipRectCandidate;
  if (m_context->frameSupportsClipRects() &&
      IsAABB(path->getRawPath(), &clipRectCandidate))
  {
    clipRectImpl(clipRectCandidate, path);
  }
  else
  {
    clipPathImpl(path);
  }
```

For example, an outer horizontal interval from 10 to 110 intersected with one from 80 to 150 leaves 80 to 110. Take the larger left and smaller right values. Repeat with the top and bottom edges. If either resulting dimension is zero or negative, reject the draw. Always transform both regions into a common space before this test.

```mermaid
flowchart TD
    A[Save current state] --> B[Install filled clip]
    B --> C{Empty region?}
    C -->|Yes| D[Skip affected draws]
    C -->|No| E{Supported rectangle?}
    E -->|Yes| F[Prepare rectangle constraints]
    E -->|No| G[Record path in clip stack]
    G --> H[Apply clip for paint]
    F --> H
    H --> I[Draw visible content]
    I --> J[Restore state]
    D --> J
```

A saved state can live longer than the memory used by a logical flush. An epoch identifies a generation of that memory. Rebuild the inverse matrix if its generation changed. The inverse maps sample locations back into clip coordinates.

Source `../rive-runtime/renderer/src/rive_renderer.cpp:1229–1238`

```cpp
  if (renderState.clipRectInverseMatrix != nullptr &&
      renderState.clipRectEpoch != m_context->clipEpoch())
  {
    // Made before a flush, which may have recycled its memory.
    makeClipRectInverseMatrix(renderState);
  }

  draw->setClipRect(
      renderState.clipRectInverseMatrix,
      renderState.overallClipPixelBounds);
```

For path clips the search checks both identifier and epoch. See lines 1256–1265. This prevents a reused number in a fresh buffer from masquerading as an earlier clip.

## Intersect two soft edges

A shader is a program that runs on the graphics device. A fragment shader computes a potential contribution to a pixel. The following fragments come from the raster-order path variant. Pixel local storage lets it keep values associated with the current pixel across contributions.

Imagine a circular player portrait inside a rounded panel. One pixel on the panel edge has coverage 0.7. The circle contributes coverage 0.4. The shader first reads the enclosing clip. If its identifier does not match, the enclosing coverage is zero.

Source `../rive-runtime/renderer/src/shaders/draw_raster_order_path.frag:97–105`

```glsl
        half2 clipData = unpackHalf2x16(PLS_LOADUI(clipBuffer));
        half clipContentID = clipData.g;
        half outerClipCoverage;
        if (clipContentID != clipID)
        {
          // First hit: either clipBuffer contains outerClipCoverage,
          // or this pixel is not inside the outer clip and
          // outerClipCoverage is zero.
          outerClipCoverage = clipContentID == outerClipID ? clipData.r : .0;
```

The shader can visit the pixel again while building the inner clip. It needs the original enclosing coverage even after the inner result replaced it. The first visit saves that value in scratch storage. Later visits recover it.

Source `../rive-runtime/renderer/src/shaders/draw_raster_order_path.frag:107–113`

```glsl
          // Stash outerClipCoverage before overwriting clipBuffer, in
          // case we hit this pixel again and need it. (Not necessary
          // when drawing interior triangles because they always go
          // last and don't overlap.)
          PLS_STORE4F(
              scratchColorBuffer,
              make_half4(outerClipCoverage, .0, .0, .0));
```

Source `../rive-runtime/renderer/src/shaders/draw_raster_order_path.frag:118–127`

```glsl
          // Subsequent hit: outerClipCoverage is stashed in
          // scratchColorBuffer.
          outerClipCoverage = PLS_LOAD4F(scratchColorBuffer).r;
      #ifndef @DRAW_INTERIOR_TRIANGLES
          // Since interior triangles are always last, there's no need
          // to preserve this value.
          PLS_PRESERVE_4F(scratchColorBuffer);
      #endif
        }
        coverage = min(coverage, outerClipCoverage);
```

It takes the smaller value, 0.4. This rule keeps a clip stable when an identical edge clips itself. Multiplying two identical 0.4 edges would reduce them to 0.16. A minimum is an approximation for distinct crossing edges. The two coverage numbers alone cannot specify the exact shared area within a pixel.

The shader packs coverage and the identifier into one word using two half-precision values. It preserves the color while updating clip state.

Source `../rive-runtime/renderer/src/shaders/draw_raster_order_path.frag:131–132`

```glsl
    PLS_STOREUI(clipBuffer, packHalf2x16(make_half2(coverage, clipID)));
    PLS_PRESERVE_4F(colorBuffer);
```

Painting checks exact equality. An old identifier with a larger numeric value still fails. A fractional rectangle can further restrict the result through a separate branch on lines 154–160.

Source `../rive-runtime/renderer/src/shaders/draw_raster_order_path.frag:144–150`

```glsl
        // Clip IDs are not necessarily drawn in monotonically
        // increasing order, so always check exact equality of the
        // clipID.
        half2 clipData = unpackHalf2x16(PLS_LOADUI(clipBuffer));
        half clipContentID = clipData.g;
        coverage = (clipContentID == clipID) ? min(clipData.r, coverage)
                                             : make_half(.0);
```

## Blend one shape once

**Key insight.** Several fragments from the same path can reach a pixel. Each update must combine the latest coverage with the destination that existed before the path. Blending again over an earlier partial result would make a translucent shape too dark or too opaque along triangle edges.

The shader compares the path identifier to the one in the coverage buffer. Its first visit saves the destination for overlapping geometry. A later visit reads the saved color. Interior triangles have a separate optimization because they run last without overlapping one another.

Source `../rive-runtime/renderer/src/shaders/draw_raster_order_path.frag:171–185`

```glsl
    half4 dstColorPremul;
    if (coverageBufferID != v_pathID)
    {
      // This is the first fragment from pathID to touch this pixel.
      dstColorPremul = PLS_LOAD4F(colorBuffer);
  #ifndef @DRAW_INTERIOR_TRIANGLES
      // We don't need to store coverage when drawing interior triangles
      // because they always go last and don't overlap, so every fragment
      // is the final one in the path.
      PLS_STORE4F(scratchColorBuffer, dstColorPremul);
  #endif
    }
    else
    {
      dstColorPremul = PLS_LOAD4F(scratchColorBuffer);
```

Alpha represents opacity from zero to one. Premultiplied color stores each color channel multiplied by alpha. A red paint with alpha 0.6 therefore stores `(0.6, 0, 0, 0.6)`. For coverage 0.5, scale all four channels to `(0.3, 0, 0, 0.3)`.

Source `../rive-runtime/renderer/src/shaders/draw_raster_order_path.frag:205–210`

```glsl
    color *= coverage;

    // Save paint alpha before destructively updating it with the
    // dstColor.
    half paintAlpha = color.a;
    color += dstColorPremul * (1. - paintAlpha);
```

Take an opaque blue destination `(0, 0, 1, 1)`. Its surviving multiplier is `1 − 0.3 = 0.7`. The resulting color is `(0.3, 0, 0.7, 1)`. These numbers describe the shader's arithmetic before dithering and display conversion. Dithering adds a small variation to reduce visible bands when stored colors have limited precision.

For advanced modes, the shader computes a blend color using the destination before applying coverage. A port that only changes the alpha blend factor cannot express every such function.

Source `../rive-runtime/renderer/src/shaders/draw_raster_order_path.frag:195–203`

```glsl
    if (@ENABLE_ADVANCED_BLEND &&
        v_blendMode != cast_uint_to_half(BLEND_SRC_OVER))
    {
      color.rgb = advanced_color_blend(
                      color.rgb,
                      dstColorPremul,
                      cast_half_to_ushort(v_blendMode)) *
                  color.a;
    }
```

## Fade a group or fade each child

The state stack can scale the opacity of subsequent drawing. Two nested factors of 0.5 produce a factor of 0.25. The lower clamp prevents a negative product.

Source `../rive-runtime/renderer/src/rive_renderer.cpp:214–219`

```cpp
void RiveRenderer::modulateOpacity(float opacity)
{
  m_renderStateStack.back().modulatedOpacity = std::max(
      0.0f,
      m_renderStateStack.back().modulatedOpacity * opacity);
}
```

Now consider two opaque white stars over black. Fade each star to 0.5. The overlap reaches `0.5 + 0.5 × 0.5 = 0.75` in each color channel. To keep the entire flash at 0.5, first paint both stars at full strength into a transparent image. Then composite that image once with opacity 0.5. This example demonstrates a design choice for a celebration effect.

## Mask an entire layer

A layer mask uses another image to determine how much content survives at each location. The local runtime defines four modes. Luminance uses a weighted combination of red, green and blue. Inversion exchanges the kept and discarded parts.

Source `../rive-runtime/include/rive/shapes/paint/layer_mask_mode.hpp:16–22`

```cpp
enum class LayerMaskMode : uint8_t
{
  alpha = 0,             // f = mask.a
  invertedAlpha = 1,     // f = 1 - mask.a
  luminance = 2,         // f = luma(mask.rgb)
  invertedLuminance = 3, // f = 1 - luma(mask.rgb)
};
```

The layer compositor receives three canvases. Content and coverage become sample views. The result becomes a render target. A view identifies which texture data an operation can access. Missing views stop the operation. A failed pipeline lookup also sets a failure flag on this compositor.

Source `../rive-runtime/renderer/src/ore/layer_mask_compositor.cpp:125–138`

```cpp
  Pipeline* pipeline = m_failed ? nullptr : pipelineFor(ore, mode);
  if (pipeline == nullptr)
  {
    m_failed = true;
    return false;
  }
  rcp<TextureView> contentView = ore.wrapCanvasSampleView(content);
  rcp<TextureView> coverageView = ore.wrapCanvasSampleView(coverage);
  rcp<TextureView> resultView = ore.wrapCanvasTexture(result);
  if (contentView == nullptr || coverageView == nullptr ||
      resultView == nullptr)
  {
    return false;
  }
```

```mermaid
flowchart LR
    A[Content canvas] --> C[Bind two sample views]
    B[Coverage canvas] --> C
    D[Mask mode] --> E[Select pipeline]
    C --> Q{Pipeline, views, group and pass ready?}
    E --> Q
    Q -->|Yes| F[Draw triangle into cleared result]
    Q -->|No| R[Return failure to caller]
    F --> G[Store masked color]
    G --> H[Composite with scene]
```

The result starts as transparent black. The pass stores its output, sets a viewport matching the result and draws three vertices. A triangle can cover an entire rectangle when its corners extend past the viewport. The device clips the excess.

Source `../rive-runtime/renderer/src/ore/layer_mask_compositor.cpp:153–159`

```cpp
  RenderPassDesc passDesc{};
  passDesc.colorAttachments[0].view = resultView.get();
  passDesc.colorAttachments[0].loadOp = LoadOp::clear;
  passDesc.colorAttachments[0].storeOp = StoreOp::store;
  passDesc.colorAttachments[0].clearColor = {0.f, 0.f, 0.f, 0.f};
  passDesc.colorCount = 1;
  passDesc.label = "layer mask";
```

Source `../rive-runtime/renderer/src/ore/layer_mask_compositor.cpp:165–174`

```cpp
  pass->setPipeline(pipeline);
  pass->setBindGroup(0, group.get());
  pass->setViewport(
      0,
      0,
      static_cast<float>(result->width()),
      static_cast<float>(result->height()));
  pass->draw(3);
  pass->finish();
  return true;
```

A useful test comes from the renderer's pixel tests. A half-transparent white mask should transmit the same amount through the alpha and luminance modes. Dividing the mask color by alpha before computing luminance would turn half-white into full-white.

Source `../rive-runtime/tests/unit_tests/renderer/layer_mask_pixel_test.cpp:744–749`

```cpp
  // The unmultiply trap. A 50% white mask is premultiplied to
  // (128,128,128,128), so alpha gives f = 0.5 and luminance gives
  // dot((0.5,0.5,0.5), coeffs) = 0.5 -- but only if luminance is taken on the
  // PREMULTIPLIED texel. A shader that "helpfully" unmultiplies first yields
  // f = 1.0 and this fails, which is exactly the bug worth pinning.
  const MaskWindow kind = GENERATE(MaskWindow::metal, MaskWindow::angleMSAA);
```

### Trace a failed mask

At `../rive-runtime/renderer/src/ore/layer_mask_compositor.cpp:125–166` a missing pipeline sets `m_failed`. The next call on that compositor checks the flag before asking for another pipeline. Missing views, a missing bind group and a missing render pass also return false. Those branches do not set that flag here. This distinction matters for recovery. Retrying a transient view failure can succeed, while repeatedly using the same failed pipeline owner can keep failing.

The deferred replayer checks that return value and tries to clear the result at `../rive-runtime/renderer/include/rive/renderer/cmd/deferred_replayer.hpp:786–795`. When investigating an invisible layer, check the warning before adjusting mask opacity. A failed composition and a valid fully transparent mask can look the same.

## Check clip and mask arithmetic independently

This Python 3 exercise predicts three outcomes. Repeating a clip preserves 0.4. Applying two independent opacity factors produces 0.16. Dividing the half-white mask by its own alpha before measuring luminance produces the wrong value of one.

```sh
python3 - <<'PY'
edge = .4
mask = (.5, .5, .5, .5)
def white_luminance(rgb):
    assert rgb[0] == rgb[1] == rgb[2]
    return rgb[0]

correct = white_luminance(mask[:3])
wrong = white_luminance([v / mask[3] for v in mask[:3]])
print(min(edge, edge), round(edge * edge, 2), correct, wrong)
assert min(edge, edge) == edge
assert correct == mask[3] and wrong == 1
assert correct + (1 - correct) == 1
PY
```

Equal red, green and blue let any normalized luminance weights give the same answer. This isolates the premultiplication bug from the choice of weights. It cannot test the individual weights. Add separate red, green and blue fixtures for that purpose. When the mask result is empty instead of too bright, inspect [deferred composition failure](13b-threading.md).

## Transfer the rules to wgpu

Start with a premultiplied source-over pipeline. Use one as the source factor and one minus source alpha as the destination factor for both color and alpha. Convert straight color inputs exactly once. Keep an explicit record of which textures already contain premultiplied values.

Use a scissor for integer rectangles. For a soft irregular clip, render its coverage to a separate texture. For a nested clip, read the previous texture and write the minimum into another. Alternate textures to avoid sampling the current output attachment. Match the origin and scale of the mask to the content. A one-pixel translation can produce a bright fringe.

At 1280 by 720, four bytes per pixel require 3,686,400 bytes per single-sample color image. Three equal images require 11,059,200 bytes before alignment or auxiliary storage. Restrict small effects to their bounds. Expand the bounds for blur and antialiasing. Reuse a temporary image only after its final consumer finishes.

Validate the port with one edge repeated twice, two overlapping stars, a half-white mask and a clip spanning a forced flush. Compare the stored pixel channels before display conversion. These tests distinguish errors in coverage, object order, alpha representation and resource lifetime.

**Next step.** Use the [wgpu reconstruction](16-wgpu.md) to place these passes in a complete frame.
