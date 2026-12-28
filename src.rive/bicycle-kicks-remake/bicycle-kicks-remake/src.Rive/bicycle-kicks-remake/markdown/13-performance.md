# How the renderer fits a frame into memory and keeps paint in order

A player marker changes position every frame. A menu frame can contain dozens of unchanged shapes. Both reach the same queue. The [path chapter](12-paths.md) explained how one outline becomes work. Here we follow a list of outlines until the graphics processing unit (GPU) can process it.

A **draw** asks for one visual operation. A **batch** combines compatible work. A **logical flush** closes a list whose resources must fit together. A **frame** can contain several such lists. A backend translates them into commands for the device. Counting shapes tells us surprisingly little about those commands.

## Try sorting three paper cutouts

Put a red badge on the left of a desk and a blue badge on the right. Tape a transparent yellow star over the red badge. Write the order on three cards. Can you move the blue card to the front? Yes, because the blue badge touches neither of the others. Put the red badge over the star instead and the opaque red paper hides it. The picture changes.

A renderer saves setup work when consecutive cards use the same tools. The challenge is to find a cheaper order that still produces the same picture. The test below uses enclosing rectangles. When rectangles overlap, keeping the original order is a safe first choice even if the actual outlines miss each other.

## Reject work before allocating space

An absent draw or one whose pixel bounds miss the frame can leave immediately. Bounds are conservative rectangles around what the draw might affect. A rotating arrow can fit inside the viewport while most of its original artboard lies outside. Test the transformed draw.

Source `../rive-runtime/renderer/src/rive_renderer.cpp:1106–1113`

```cpp
  if (draw.get() == nullptr)
  {
    return;
  }
  if (m_context->isOutsideCurrentFrame(draw->pixelBounds()))
  {
    return;
  }
```

The renderer prepares clip operations alongside the paint they constrain. A clip describes where subsequent drawing is allowed. When the clip hides everything, the renderer can skip the paint. When it cannot fit the clip, the renderer starts another list.

Source `../rive-runtime/renderer/src/rive_renderer.cpp:1121–1132`

```cpp
    auto applyClipResult = applyClip(draw.get(), drawBatchList);
    if (applyClipResult == ApplyClipResult::failure)
    {
      // There wasn't room in the GPU buffers for this path draw. Flush
      // and try again.
      m_context->logicalFlush();
      continue;
    }
    else if (applyClipResult == ApplyClipResult::fullyClipped)
    {
      return;
    }
```

A path consumes identifiers, contour entries and spokes for the triangles that approximate curves. Each pool has a separate ceiling. Check the sum for the entire incoming batch. Include reserved contour entries even when the last actual contour fits.

Source `../rive-runtime/renderer/src/render_context.cpp:673–681`

```cpp
  if (countsWithNewBatch.pathCount > m_ctx->m_maxPathID ||
      countsWithNewBatch.contourCount() + PaddingContourIDsPerFlush >
          kMaxContourID ||
      countsWithNewBatch.midpointFanTessSpokeCount +
              countsWithNewBatch.outerCubicTessSpokeCount >
          kMaxTessellationSpokeCountBeforePadding)
  {
    return false;
  }
```

Take a teaching example with space for 100 spokes. A batch requiring 18 after 90 would reach 108. A fresh list can accept 18. A batch that requires 108 alone fails again. This distinction explains the two attempts in `RiveRenderer::clipAndPushDraw` at lines 1115–1118.

Source `../rive-runtime/renderer/src/rive_renderer.cpp:1134–1145`

```cpp
    drawBatchList.push_back(std::move(draw));
    if (!m_context->pushDraws(drawBatchList.data(), drawBatchList.size()))
    {
      // There wasn't room in the GPU buffers for this path draw. Flush
      // and try again.
      m_context->logicalFlush();
      // Reclaim "draw" because we will use it again on the next
      // iteration.
      draw = std::move(drawBatchList.back());
      assert(draw != nullptr);
      continue;
    }
```

The move into the list transfers ownership. If the context declines, the last element still owns the original draw. Moving it back allows the next attempt to reconstruct the clips around it. After both attempts fail, lines 1151–1155 report excessive complexity. A missing shape can indicate a resource problem even when its coordinates are valid.

```mermaid
flowchart TD
    A[Draw inside frame] --> B[Collect needed clips]
    B -->|Fully hidden| C[Skip]
    B -->|Clip collection succeeds| D[Try clips and paint together]
    D -->|Accepted| E[Keep in current list]
    B -->|Failure| F[Open new logical flush]
    D -->|Rejected| R[Open new list and reclaim paint]
    R --> G
    F --> G{First failure?}
    G -->|Yes| B
    G -->|No| H[Report complexity]
```

**Key insight.** The word *flush* can mislead you during profiling. This function starts a new list on the processor. The device submission comes later. A clip identifier from an older list can refer to discarded pixels, so the function changes the clip epoch. The epoch identifies which generation of clip data is valid.

Source `../rive-runtime/renderer/src/render_context.cpp:934–941`

```cpp
  // Reset clipping state after every logical flush because the clip buffer is
  // not preserved between render passes.
  m_clipContentID = 0;
  ++m_clipEpoch;

  // Don't issue any GPU commands between logical flushes. Instead, build up a
  // list of flushes that we will submit all at once at the end of the frame.
  m_logicalFlushes.emplace_back(new LogicalFlush(this));
```

## Share color samples and soft edges

A gradient assigns colors to positions called stops. A texture stores values in a grid. A single grid value is a texel. Two endpoint colors can represent a straight ramp if the hardware interpolates between them. A midpoint stop with its own color can break that assumption.

Source `../rive-runtime/renderer/src/render_context.cpp:761–765`

```cpp
  if (gradient->paintType() != PaintType::angularGradient &&
      (stopCount == 1 || (stopCount == 2 && stops[0] == 0 && stops[1] == 1)))
  {
    // This is a simple gradient that can be implemented by a two-texel
    // color ramp.
```

For an endpoint ramp, the code constructs a 64-bit key from both packed colors. A single stop repeats its color. Two objects can share the same stored colors while their coordinates choose different samples. The lookup returns the existing position.

Source `../rive-runtime/renderer/src/render_context.cpp:770–783`

```cpp
    TwoTexelRamp colorRamp = {
        colors[0],
        // Handle ramps with a single stop.
        colors[std::min<size_t>(1, stopCount - 1)]};
    uint64_t simpleKey;
    static_assert(sizeof(simpleKey) == sizeof(ColorInt) * 2);
    RIVE_INLINE_MEMCPY(&simpleKey, &colorRamp, sizeof(ColorInt) * 2);
    uint32_t rampTexelsIdx;
    auto iter = m_perFrame->m_simpleGradients.find(simpleKey);
    if (iter != m_perFrame->m_simpleGradients.end())
    {
      // This gradient is already in the texture.
      rampTexelsIdx = iter->second;
    }
```

Complex ramps get a row and their own content lookup. An angular ramp must wrap across the seam where the angle returns to zero. The shader needs the correct neighbor across that seam. This explains the angular exception even for two stops.

Source `../rive-runtime/renderer/src/render_context.cpp:807–812`

```cpp
    // This is a complex gradient. Render it to an entire row of the
    // gradient texture.
    GradientContentKey key(ref_rcp(gradient));
    auto iter = m_perFrame->m_complexGradients.find(key);
    uint16_t row;
    if (iter != m_perFrame->m_complexGradients.end())
```

Imagine 40 stars using the same yellow-to-red endpoint ramp in one list. The ramp data can occupy two texels. Forty different endpoint pairs require up to 80 such texels. This estimate excludes texture alignment, metadata and the shapes themselves. Reducing gradient variation can reduce setup work while leaving overdraw unchanged. **Overdraw** means shading the same screen location repeatedly.

Feathering makes a boundary fade across a band. An atlas packs many small images into one larger texture. Backend capabilities and projected softness influence whether a feather goes through the atlas.

Source `../rive-runtime/renderer/src/draw.cpp:879–890`

```cpp
  if (paint->getFeather() != 0)
  {
    if (platformFeatures.alwaysFeatherToAtlas ||
        interlockMode == gpu::InterlockMode::depthStencil ||
        // Always switch to the atlas once we can render quarter-resultion.
        find_atlas_feather_scale_factor(
            featherRadiusFromFeather(paint->getFeather()),
            matrixMaxScale) <= .5f)
    {
      return CoverageType::featherAtlas;
    }
  }
```

A 200 by 80 region covers 16,000 locations. Halving both dimensions leaves 4,000 before padding. A broad soft falloff can tolerate fewer samples. A fine jersey outline often needs its full detail. The decision above uses the projected feather scale, including the matrix scale. The same artwork can cross the threshold as a camera zooms.

Source `../rive-runtime/renderer/src/render_context.cpp:871–884`

```cpp
  uint16_t paddedWidth = std::min<uint16_t>(
      drawWidth + desiredPadding * 2,
      atlasMaxWidth);
  uint16_t paddedHeight = std::min<uint16_t>(
      drawHeight + desiredPadding * 2,
      atlasMaxHeight);
  int16_t ix, iy;
  if (!m_featherAtlasRectanizer->addRect(paddedWidth, paddedHeight, &ix, &iy))
  {
    // Delete the rectanizer if it wasn't big enough for this path. It will
    // be reallocated to a large enough size on the next call.
    m_featherAtlasRectanizer = std::nullopt;
    return false;
  }
```

The packer requests padding on both sides of each axis. Texture filtering near an edge can otherwise pick up values from the neighboring image. A failed placement invalidates the packer. A new attempt can choose a larger allocation within device limits. A packer can fail even when the total free area seems sufficient. Two separate 50 by 50 holes cannot hold one 80 by 30 rectangle.

## Find which draws can move

Consider a left goal badge A, a right goal badge B and a translucent flash C over A. Swapping A and B cannot affect a pixel if their bounds are disjoint. Moving C behind A changes the result. A global sort by texture would risk that error.

The reordering path uses an intersection board. It inserts the draw rectangle and reserves room for its passes. A subpass is one part of a draw that needs multiple operations. These passes can occupy several groups while retaining one depth index.

Source `../rive-runtime/renderer/src/render_context.cpp:2042–2046`

```cpp
      int16_t baseDrawGroupIdx = intersectionBoard->addRectangle(
          drawBounds,
          kOverlapBits,
          kDisallowOverlapMask,
          allSubpassesInSameDrawGroup ? 1 : maxSubpasses);
```

A conservative intersection can prevent a safe swap. For example, two outlines on opposite sides of a hollow ring can share bounding space with the ring while touching none of its paint. A more exact test would cost extra work. Start with rectangles in a port. Measure unnecessary splits before designing a more expensive test.

Source `../rive-runtime/renderer/src/render_context.cpp:1890–1897`

```cpp
        {.entry = SortEntry::drawGroup, .bitCount = 15},

        // Within sub-groups of non-overlapping draws, sort similar draw
        // types together.
        {.entry = SortEntry::drawType, .bitCount = 3},

        // Within sub-groups of matching draw type, sort by texture binding.
        {.entry = SortEntry::textureHash, .bitCount = 14},
```

The ordering key gives group membership priority over draw type and texture. A scissor is a rectangular hardware limit on writes. Changing that rectangle can break a batch. The remaining key fields include blend mode, contents and subpass index. See lines 1903–1916. A short texture hash can collide. Only use it to improve ordering. Check actual resource compatibility before combining commands.

```mermaid
flowchart LR
    A[A left badge] --> G[Group one]
    B[B right badge] --> G
    C[C flash over A] --> H[Later group]
    G --> I[Sort compatible work within group one]
    I --> J[Draw badges]
    J --> K[Atomic mode barrier]
    H --> L[Draw flash]
    K --> L
```

In the atomic mode, a barrier coordinates earlier and later memory operations. The implementation requests one on a group change and after initialization. The batch break prevents the merge step from crossing it.

Source `../rive-runtime/renderer/src/render_context.cpp:2218–2222`

```cpp
        // In atomic mode, we need barriers any time draws overlap.
        // Insert a barrier every time the drawGroupIdx changes.
        barriersForKeyDiffs.push_back(
            {keyBuilder.mask(SortEntry::drawGroup),
             BarrierFlags::plsAtomic | BarrierFlags::drawBatchBreak});
```

If adjacent batches are compatible and their data is contiguous, extending the current range can be enough. With an index shift of zero, a range starting at 12 with count 8 can absorb a range starting at 20.

Source `../rive-runtime/renderer/src/render_context.cpp:4700–4711`

```cpp
      if (!enums::is_flag_set(
              m_pendingBarriers,
              gpu::BarrierFlags::elementRangeBreak))
      {
        if (elementRangeTail->base +
                (elementRangeTail->count << elementIdxShift) ==
            baseElement)
        {
          // Splice immediately after elementRangeTail.
          batch = currentBatch;
          elementRangeTail->count += elementCount;
        }
```

Lines 4712–4719 handle the reverse adjacency. Lines 4723–4740 can append another range in depth and stencil mode. That mode sometimes reuses geometry from an earlier pass. One batch can therefore describe more than one range. Count backend draw calls separately.

## Write resources and submit

Mapping makes buffer storage accessible for writing. The context passes frame numbers to its backend, maps resources and walks the accumulated lists.

Source `../rive-runtime/renderer/src/render_context.cpp:1179–1187`

```cpp
  m_impl->prepareToFlush(
      flushResources.currentFrameNumber,
      flushResources.safeFrameNumber);
  if (mapResourceBuffers(resourceRequirements))
  {
    for (const auto& flush : m_logicalFlushes)
    {
      flush->writeResources();
    }
```

A zero-sized target skips the backend draw loop. Failed mapping produces a diagnostic and cleanup. In a port, test window minimization separately from memory pressure. Both can produce a blank frame through different branches.

Source `../rive-runtime/renderer/src/render_context.cpp:1225–1235`

```cpp
      for (const auto& flush : m_logicalFlushes)
      {
        m_impl->flush(flush->desc());
      }
    }
  }
  else
  {
    fprintf(stderr, "Buffer mapping failed, cannot render.\n");
    unmapResourceBuffers(resourceRequirements);
  }
```

### Diagnose a missing flash

The two-attempt loop in `../rive-runtime/renderer/src/rive_renderer.cpp:1106–1145` can recover from temporary crowding. It cannot fit a draw that exceeds the capacity of an empty list. Try the earlier 100-spoke example twice. A draw needing 18 after 90 fits after the retry. A draw needing 108 on its own still fails. Include any required clip work when counting.

A missing flash with the complexity diagnostic calls for simpler geometry, a smaller clip stack or a different capacity. Repeating the flush indefinitely would hang the frame. A missing flash without that diagnostic points to different checks. Start with the projected bounds and current clip. Count accepted draws before changing shader code.

## Build a measurement harness for the soccer scene

Use the editable game's field image, marker and labels as three switches. Keep the same camera trace and resolution for each comparison. Add a synthetic full-screen flash and a row of identical small gradients as separate tests. These are proposed experiments. The source does not provide timings for the original match.

| Change | Record | What would explain the result |
| --- | --- | --- |
| Double both screen dimensions | GPU time and shaded area | Four times the pixels can expose fill cost |
| Spread the same flashes apart | Group count and barriers | Fewer overlaps may unlock ordering changes |
| Vary endpoint colors | Unique ramp keys and rows | More setup work with equal geometry |
| Sweep camera zoom | Spokes, atlas dimensions and bytes | Projected size changes two decisions |
| Force a tiny list budget | Retries and image differences | Clip reconstruction must survive list boundaries |

For a first `wgpu` implementation, keep one ordered vector of commands. Split on capacity and incompatible state. Upload packed data in a few contiguous writes. Retain resource handles until their submissions finish. Add disjoint reordering only after an ordered reference image passes. Use the synchronization rules of the chosen backend. A Rive barrier flag alone cannot synchronize a shader in another graphics interface.

At 60 frames per second, one interval lasts roughly 16.67 milliseconds. Measure processor preparation and GPU execution separately because they can overlap. Report the median and the 95th percentile after warm-up. Retain a cold first frame to identify allocation or pipeline creation spikes. A faster average can conceal a visible hitch on the first bicycle kick.

Follow a group into [the device backend](13a-backends.md) to see the cost of each barrier. Trace [recording and resource retirement](13b-threading.md) to distinguish list completion from device completion.

**Next step.** Follow [text from a player name to outlines](14-text.md). A short string can create many path operations, yet its glyph outlines can remain useful across frames.
