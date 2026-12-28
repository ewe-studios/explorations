# Why the same vector frame takes four different routes

Imagine a white arc crossing the selected player's gold triangle. Both touch one pixel. To paint the arc correctly, the device needs the color left by the triangle. That dependency stays the same on a Mac, a phone and a browser. The available synchronization and memory differ.

The [frame scheduler](13-performance.md) groups compatible draws. Now trace what a graphics processing unit (GPU) backend does with those groups. These branches describe the local C++ implementation. The supplied recording contains no trace of the device features, host options or selected mode. Treat the device cases below as conditional predictions.

## Follow two pencils to one square

Imagine two children coloring the same square. One adds a gold stripe and one adds a blue stripe. Each needs to see the color already there. If both read white first, each can erase the other's work. They could take turns, or they could write their contributions on a shared tally and combine the marks later. Either plan needs a rule about who finishes first when the paint order matters.

The graphics device works on many pieces of a picture at once. A **backend** turns Rive's drawing requests into commands that one graphics system understands. A **barrier** tells the device which earlier changes must be visible before later work proceeds. A **pass** is a group of commands that draw into the same set of images. On one device a barrier can stay within a pass. On another it can require closing the pass and opening the next one. That difference can cost time even when both pictures look identical.

## Separate device facts from frame choices

The context records which operations the backend can provide. The frame descriptor then expresses what this frame needs. A successful Metal device creation answers only the first part of that investigation. It says nothing about framebuffer reads, which let a fragment inspect the current color.

A request for multisample antialiasing (MSAA) takes priority. Multisampling stores more than one visibility sample for a screen pixel. Inkbleed uses the same depth and stencil family with a different setup. Without either request, a compatible clockwise override gets the next opportunity.

Source `../rive-runtime/renderer/src/render_context.cpp:492–501`

```cpp
  if (frameDescriptor.msaaSampleCount != 0 || frameDescriptor.enableInkbleed)
  {
    return gpu::InterlockMode::depthStencil;
  }
  if (frameDescriptor.clockwiseFillOverride &&
      platformFeatures().supportsClockwiseMode &&
      !frameDescriptor.disableRasterOrdering)
  {
    return gpu::InterlockMode::clockwise;
  }
```

**Key insight.** Disabling raster ordering has a condition. Rive keeps it when the device lacks an atomic alternative. Also, making atomic mode available cannot override a frame's explicit multisample request.

Source `../rive-runtime/renderer/src/render_context.cpp:502–515`

```cpp
  if (platformFeatures().supportsRasterOrderingMode &&
      (!frameDescriptor.disableRasterOrdering ||
       // Only respect "disableRasterOrdering" if we have atomic mode to fall
       // back on.
       // FIXME: This API can be improved.
       !platformFeatures().supportsAtomicMode))
  {
    return gpu::InterlockMode::rasterOrdering;
  }
  if (platformFeatures().supportsAtomicMode)
  {
    return gpu::InterlockMode::atomics;
  }
  return gpu::InterlockMode::depthStencil;
```

```mermaid
flowchart TD
    A[Backend builds capability flags] --> B[Normalize frame descriptor]
    B --> C{Samples requested or inkbleed?}
    C -->|Yes| D[Depth and stencil]
    C -->|No| E{Clockwise requested and permitted?}
    E -->|Yes| F[Clockwise]
    E -->|No| G{Ordering supported and allowed by fallback rule?}
    G -->|Yes| H[Raster ordering]
    G -->|No| I{Atomic mode available?}
    I -->|Yes| J[Atomic]
    I -->|No| K[Set four samples after fallback selection]
    K --> D
```

An involuntary depth and stencil fallback uses four samples and warns once. Inkbleed instead clears the count and forces clockwise fill. See `renderer/src/render_context.cpp` lines 526–554. A missing warning on the second frame tells you little. Record the resulting mode and sample count on every frame during diagnosis.

## Metal can discard temporary attachments after the pass

The desktop branch tests a GPU family and a host option. Its simulator branch above these lines disables programmable blending. Device builds for iOS, visionOS and tvOS take another branch at lines 622–631. It enables programmable blending and disables atomic mode.

Source `../rive-runtime/renderer/src/metal/render_context_metal_impl.mm:638–649`

```cpp
#else
  m_metalFeatures
      .supportsProgrammableBlending = [m_gpu
                                          supportsFamily:MTLGPUFamilyApple1] &&
                                      !contextOptions.disableFramebufferReads;
  m_platformFeatures.supportsAtomicMode = true;
#endif
  // Programmable blending is exactly what rasterOrdering mode needs.
  m_platformFeatures
      .supportsRasterOrderingMode = m_metalFeatures
                                        .supportsProgrammableBlending;
  m_platformFeatures.atomicPLSInitNeedsDraw = true;
```

On the desktop branch, disabling framebuffer reads can move the same art from raster ordering to atomics. A failure to create a Metal device occurs earlier. No branch here creates a missing device or grants a process permission to reach one.

When raster ordering is available, the target prepares three temporary textures. The first two use an unsigned 32-bit integer per pixel. The last uses the color format of the target.

Source `../rive-runtime/renderer/src/metal/render_context_metal_impl.mm:922–930`

```cpp
  if (platformFeatures.supportsRasterOrderingMode)
  {
    m_coverageMemorylessTexture = make_pls_memoryless_texture(
        gpu, MTLPixelFormatR32Uint, width, height);
    m_clipMemorylessTexture = make_pls_memoryless_texture(
        gpu, MTLPixelFormatR32Uint, width, height);
    m_scratchColorMemorylessTexture = make_pls_memoryless_texture(
        gpu, m_pixelFormat, width, height);
  }
```

Pixel local storage (PLS) keeps intermediate values for one pixel as successive fragments touch it. Think of scratch color as the background before this particular path started. The shader writes that value on its first overlapping visit. Correct later visits can therefore read it without an initial clear.

Source `../rive-runtime/renderer/src/metal/render_context_metal_impl.mm:2221–2226`

```cpp
    pass.colorAttachments[SCRATCH_COLOR_PLANE_IDX]
        .texture = renderTarget->m_scratchColorMemorylessTexture;
    pass.colorAttachments[SCRATCH_COLOR_PLANE_IDX]
        .loadAction = MTLLoadActionDontCare;
    pass.colorAttachments[SCRATCH_COLOR_PLANE_IDX]
        .storeAction = MTLStoreActionDontCare;
```

Clip and coverage have a different lifetime. Their initial identifiers distinguish untouched pixels from live paths. The pass clears them and permits their contents to disappear at the end. See lines 2214–2219 for the clip.

Source `../rive-runtime/renderer/src/metal/render_context_metal_impl.mm:2228–2234`

```cpp
    pass.colorAttachments[COVERAGE_PLANE_IDX]
        .texture = renderTarget->m_coverageMemorylessTexture;
    pass.colorAttachments[COVERAGE_PLANE_IDX].loadAction = MTLLoadActionClear;
    pass.colorAttachments[COVERAGE_PLANE_IDX].clearColor = MTLClearColorMake(
        desc.coverageClearValue, 0, 0, 0);
    pass.colorAttachments[COVERAGE_PLANE_IDX]
        .storeAction = MTLStoreActionDontCare;
```

At 1280 by 720 with four-byte color, those three planes represent 11,059,200 bytes of logical values. Memoryless storage lets the GPU use temporary tile storage without preserving a full image for the next pass. The arithmetic describes data volume. It cannot tell us the physical memory traffic on a device.

When an atomic batch needs synchronization, Metal can use a fragment-stage memory barrier, rely on raster order groups or break the pass. The last option ends encoding and loads earlier color into the replacement pass. See lines 1835–1848 for the first two cases.

Source `../rive-runtime/renderer/src/metal/render_context_metal_impl.mm:1850–1858`

```cpp
    case PipelineBarrierType::renderPassBreak:
      // On very old hardware that can't support barriers, we just take a
      // sledge hammer and break the entire render pass between overlapping
      // draws.
      // TODO: Is there a lighter way to achieve this?
      [encoder endEncoding];
      pass.colorAttachments[COLOR_PLANE_IDX].loadAction = MTLLoadActionLoad;
      return makeRenderPassForDraws(
          desc, pass, commandBuffer, baselineMiscFlags);
```

A pass break can introduce extra attachment traffic and require a new encoder. The cost grows with the number of dependent groups. A single unrelated star in the opposite corner can often share a group. Forty translucent stars in the same corner create a harder scheduling problem.

## Vulkan separates compiled shaders, device features and driver policy

Vulkan requires compatible code in the build. If the atomic shader binary was omitted, an atomic-capable device cannot supply that missing program. On Android the compiled version also needs fragment stores, atomics and an explicit request.

Source `../rive-runtime/renderer/src/vulkan/render_context_vulkan_impl.cpp:1215–1232`

```cpp
  m_platformFeatures.supportsRasterOrderingMode =
      !contextOptions.forceAtomicMode &&
      m_vk->features.rasterizationOrderColorAttachmentAccess;
#if !defined(WITH_VULKAN_ATOMICS)
  // The atomic SPIR-V isn't compiled in.
  m_platformFeatures.supportsAtomicMode = false;
#elif defined(RIVE_ANDROID)
  m_platformFeatures
      .supportsAtomicMode = m_vk->features.fragmentStoresAndAtomics &&
                            // For now, disable gpu::InterlockMode::atomics on
                            // Android unless explicitly requested. We will
                            // focus on stabilizing MSAA first, and then roll
                            // this mode back in.
                            contextOptions.forceAtomicMode;
#else
  m_platformFeatures.supportsAtomicMode = m_vk->features
                                              .fragmentStoresAndAtomics;
#endif
```

A later vendor switch changes the result. Qualcomm loses raster ordering and uses a path identifier step of two. The source records performance and precision as the reasons. The comment about using atomics describes a preference. The earlier build and Android gates still apply.

Source `../rive-runtime/renderer/src/vulkan/render_context_vulkan_impl.cpp:1293–1299`

```cpp
    case vkutil::vendors::Qualcomm:
      // Qualcomm advertises EXT_rasterization_order_attachment_access,
      // but it's slow. Use atomics instead on this platform.
      m_platformFeatures.supportsRasterOrderingMode = false;
      // Pixel4 struggles with fine-grained fp16 path IDs.
      m_platformFeatures.pathIDGranularity = 2;
      break;
```

For example, take Android on Qualcomm without an explicit atomic request. The ordering flag becomes false. The atomic flag remains false. The non-Android clockwise branch at lines 1233–1248 does not run. A default frame reaches four-sample depth and stencil. Forcing atomics with the shader missing still cannot select them.

The ARM branch permits ordering unless the host forces atomics. The Imagination branch checks the Vulkan version. Read lines 1301–1325 before comparing devices. Those exceptions encode observations specific to this implementation. Revalidate them when targeting a different driver.

A Vulkan attachment is an image used by a rendering operation. An input attachment supplies an earlier result to a fragment. For the barrier at lines 3937–3965, the writer is color attachment output. The reader is a fragment shader.

Source `../rive-runtime/renderer/src/vulkan/render_context_vulkan_impl.cpp:3951–3957`

```cpp
      // Wait for color attachment writes to complete before we read the
      // input attachments again.
      m_vk->memoryBarrier(
          commandBuffer,
          VK_PIPELINE_STAGE_COLOR_ATTACHMENT_OUTPUT_BIT,
          VK_PIPELINE_STAGE_FRAGMENT_SHADER_BIT,
          VK_DEPENDENCY_BY_REGION_BIT,
```

Source `../rive-runtime/renderer/src/vulkan/render_context_vulkan_impl.cpp:3959–3965`

```cpp
              // TODO: We should add SHADER_READ/SHADER_WRITE flags for
              // the coverage buffer as well, but ironically, adding those
              // causes artifacts on Qualcomm. Leave them out for now
              // unless we find a case where we don't work without them.
              .srcAccessMask = VK_ACCESS_COLOR_ATTACHMENT_WRITE_BIT,
              .dstAccessMask = VK_ACCESS_INPUT_ATTACHMENT_READ_BIT,
          });
```

The access masks cover color writes and input attachment reads. The comment records a coverage-buffer concern and a driver artifact. Copying those masks into a storage-buffer implementation would leave a different dependency unaccounted for. Specify the actual readers and writers for each resource in a port.

## OpenGL and WebGL pick a storage implementation first

The OpenGL factory can disable pixel local storage entirely. On Android the native extension path also checks for framebuffer fetch and excludes some PowerVR driver versions. The other build branch checks coherent ANGLE pixel local storage and excludes Adreno. See lines 4029–4049 for Android.

Source `../rive-runtime/renderer/src/gl/render_context_gl_impl.cpp:4050–4061`

```cpp
    if (capabilities.ANGLE_shader_pixel_local_storage_coherent)
    {
      // EXT_shader_framebuffer_fetch is costly on Qualcomm, with or
      // without the "noncoherent" extension. Use MSAA on Adreno.
      if (!capabilities.isAdreno)
      {
        return MakeContext(
            rendererString,
            capabilities,
            MakePLSImplWebGL(),
            contextOptions.shaderCompilationMode);
      }
```

Coherence here matters because two fragments need a defined view of earlier values. The WebGL implementation advertises raster ordering only under that coherent capability. See `renderer/src/gl/pls_impl_webgl.cpp` lines 238–247.

On desktop OpenGL, shader image load and store gives the factory another possibility. It selects a read-write texture implementation at lines 4065–4073. That implementation can do atomics. Extra fragment ordering support enables two more modes.

Source `../rive-runtime/renderer/src/gl/pls_impl_rw_texture.cpp:44–51`

```cpp
    if (capabilities.ARB_fragment_shader_interlock ||
        capabilities.INTEL_fragment_shader_ordering)
    {
      platformFeatures->supportsRasterOrderingMode = true;
      platformFeatures->supportsClockwiseMode = true;
      platformFeatures->supportsClockwiseFixedFunctionMode = true;
    }
    platformFeatures->supportsAtomicMode = true;
```

If no implementation qualifies, the factory passes a null storage implementation at lines 4077–4081. This can still produce a working depth and stencil renderer. Seeing a game in a browser does not identify which of these paths executed.

## WebGPU makes some dependencies into whole pass boundaries

A special build guarded by `RIVE_WAGYU` examines vendor extensions. See `renderer/src/webgpu/render_context_webgpu_impl.cpp` lines 1937–1964. A portable implementation should separately check the limits available through its own device.

Source `../rive-runtime/renderer/src/webgpu/render_context_webgpu_impl.cpp:2003–2008`

```cpp
  // InterlockMode::atomics binds the color, clip, and coverage PLS planes as
  // storage buffers in the fragment stage. Only advertise support for atomic
  // mode if the device allows at least 3 buffers per stage.
  m_platformFeatures
      .supportsAtomicMode = deviceLimitsValid &&
                            deviceLimits.maxStorageBuffersPerShaderStage >= 3;
```

A distinct vertex-stage shortage can trigger texture-backed storage at lines 1966–2001. That substitution helps a vertex shader look up geometry. It does not grant a fragment shader an additional writable buffer.

For the atomic implementation, either of the following barrier flags ends a pass. The next pass starts with the upcoming draw type.

Source `../rive-runtime/renderer/src/webgpu/render_context_webgpu_impl.cpp:4135–4145`

```cpp
  void barrier(const gpu::DrawBatch& batch) override
  {
    if (enums::any_flag_set(
            batch.barriers,
            gpu::BarrierFlags::plsAtomic |
                gpu::BarrierFlags::plsAtomicPreResolve))
    {
      assert(batch.drawType != gpu::DrawType::renderPassInitialize);
      end();
      begin(batch.drawType);
    }
```

If fixed-function hardware has already blended into the output, restarting must preserve those pixels. Clearing the target on every restart would erase the field beneath the final overlay.

Source `../rive-runtime/renderer/src/webgpu/render_context_webgpu_impl.cpp:4162–4171`

```cpp
      if (m_desc.fixedFunctionColorOutput)
      {
        // FFCO renders color straight to the renderTarget, so a barrier
        // restart must preserve what this flush drew already.
        colorAttachment.loadOp = (m_desc.colorLoadAction ==
                                      gpu::LoadAction::preserveRenderTarget ||
                                  drawType !=
                                      gpu::DrawType::renderPassInitialize)
                                     ? wgpu::LoadOp::Load
                                     : wgpu::LoadOp::Clear;
```

The depth and stencil implementation also handles blends that need to read destination color. Here it can copy those pixels to another texture. Initialization with retained color can require a whole-target copy at lines 4287–4298.

Source `../rive-runtime/renderer/src/webgpu/render_context_webgpu_impl.cpp:4274–4281`

```cpp
  void barrier(const gpu::DrawBatch& batch) override
  {
    // For a dstBlend barrier, our only option in unextended WebGPU is to
    // copy out the dst pixels we want to read into a separate texture.
    if (!enums::is_flag_set(batch.barriers, gpu::BarrierFlags::dstBlend))
    {
      return;
    }
```

```mermaid
flowchart LR
    A[Dependency between groups] --> B{Backend and active mode}
    B --> C[Metal atomic]
    C --> D[Barrier or order group or restart]
    B --> E[Vulkan attachment read]
    E --> F[Regional memory dependency]
    B --> G[WebGPU atomic]
    G --> H[End pass and begin again]
    B --> I[WebGPU depth and stencil destination read]
    I --> J[Copy destination for sampling]
```

## Experiment with the decision tree

Run this standalone model using Python 3. It reproduces the frame selector and the WebGPU atomic limit gate. The three feature flags stand for the backend's final decision after driver policy. This code does not open a graphics device.

Predict the result before running. A valid three-buffer limit should enable atomics in this model with no earlier selection. Dropping one buffer or failing the limits query should select four samples on a device without ordering. A forced disable with no alternative should retain ordering. Inkbleed should override the explicit eight-sample request.

```sh
python3 - <<'PY'
def choose(order=False, atomic=False, clockwise=False, override=False,
           disable=False, samples=0, ink=False):
    if ink:
        samples, override = 0, True
    if samples or ink:
        return "depthStencil", samples
    if override and clockwise and not disable:
        return "clockwise", 0
    if order and (not disable or not atomic):
        return "rasterOrdering", 0
    if atomic:
        return "atomics", 0
    return "depthStencil", 4

for valid, limit in [(True, 3), (True, 2), (False, 8)]:
    mode = choose(atomic=valid and limit >= 3)
    print(valid, limit, *mode)
    assert mode == (("atomics", 0) if valid and limit == 3
                    else ("depthStencil", 4))
assert choose(order=True, disable=True) == ("rasterOrdering", 0)
assert choose(order=True, atomic=True, disable=True) == ("atomics", 0)
assert choose(atomic=True, samples=8, ink=True) == ("depthStencil", 0)
assert choose(order=True, clockwise=True, override=True) == ("clockwise", 0)
print("selector checks passed")
PY
```

The failed query with a nominal eight slots is the useful failure injection. A number from an unsuccessful query has no authority. A device with fewer guaranteed features can still draw the scene by spending additional samples. Count pass restarts, resolved pixels and copied destination area alongside frame time. A change in any of those quantities can explain an apparent regression with unchanged geometry.

**Next step.** Trace [recording, replay and ownership](13b-threading.md). A rendered image can outlive both the code that requested it and the thread that recorded it.
