# The 38 graphics calls between the game and Rive

Imagine a child making a puppet show. The child chooses where to put a foot and when to kick. Another person moves the puppet and lights the stage. They need to agree which puppet, which foot and which moment. A computer has the same problem when a game asks a graphics processing unit (GPU) to draw something.

A **buffer** stores numbers. A **texture** stores a grid of values such as colors. A **shader** runs a calculation for a point or a pixel. A **pipeline** tells the device which calculations to run and how to read their inputs. A **pass** groups commands that write to the same pictures. At the end, Rive can place the resulting picture behind ordinary vector text.

Here we follow the original export across that boundary. The game module is the guest. The runtime providing its functions is the host. [Integration](04b-integration.md) locates the guest inside the file. [The shader chapter](03-shaders.md) explains the programs it can select. This chapter covers the agreement between the two sides, including the private checks behind public calls.

## Establish exactly which calls exist

The supplied export contains a WebAssembly module starting at byte 9,259,422. The module occupies 769,705 bytes. Its imports specify which functions it expects to receive. Of 149 imports, 38 distinct functions belong to `rive_gpu_v1`. All 38 use 32-bit integer parameters. Results are either one such integer or no value. A pointer into guest memory also travels as an integer.

Run this read-only check from the remake root with Node.js and the sibling runtime. It compiles the module for inspection without instantiating it. Each printed row names a function, its native implementation and the first implementation line. The final three values should be `38 38 true`. A changed export needs a fresh offset from the inventory.

```sh
node <<'JS'
const fs=require('node:fs');
const bytes=fs.readFileSync(fs.readdirSync('.').find(p=>p.startsWith('81d175dc')&&p.endsWith('.riv')));
const mod=new WebAssembly.Module(bytes.subarray(9259422,9259422+769705));
const names=WebAssembly.Module.imports(mod).filter(i=>i.module==='rive_gpu_v1').map(i=>i.name);
const root='../rive-runtime/src/wasm/';
const load=p=>fs.readFileSync(root+p,'utf8');
const generated=load('wasm_natives_gen.hpp');
const native=load('wasm_scripting_vm.cpp');
const web=load('wasm_natives_web_gen.hpp');
const js=load('web/rive_scripting_pre.js');
const table=generated.split('NativeSymbol kGpuNatives[] = {')[1].split('};')[0];
const exportsSet=new Set(WebAssembly.Module.exports(mod).map(x=>x.name));
for(const name of names){
 const row=table.split('\n').find(r=>r.includes('"'+name+'"'));
 const impl=row.match(/\)(gpu\w+),/)[1]+'Impl';
 const line=native.split('\n').findIndex(x=>x.includes(' '+impl+'('))+1;
 if(!line || !generated.includes(impl+'(') ||
    !web.includes('rive_web_gpu_'+name+'(') || !js.includes("'"+name+"':"))
    throw Error(name);
 console.log(name,impl,line);
}
console.log(names.length,new Set(names).size,exportsSet.has('__riveUtf16Strings'));
JS
```

The exercise checks names and the exported compatibility marker. For this review, the binary type and import sections were also decoded separately. Each function's argument count, integer types and result count matched the generated native signature. The first ten GPU imports happen to release objects. Import order clearly cannot tell us when the game draws its first triangle.

All line ranges in the call tables refer to `../rive-runtime/src/wasm/wasm_scripting_vm.cpp` at revision `c05023f65`. They identify the implementation behind each import. Short paths starting with `src/wasm` also refer to that checkout. The tables follow a useful construction order. A live capture would be necessary to establish this particular game's call sequence, arguments and frequency.

## Cross the boundary without losing units

Native registration associates a namespace with the generated symbol table. The wrapper retrieves the virtual machine for this guest. Look at how the feature query checks a writable range. Each result occupies four bytes. A count of 19 requires 76 bytes.

Source `../rive-runtime/src/wasm/wasm_natives_gen.hpp:4625–4628`

```cpp
           wasm_runtime_register_natives(
               "rive_gpu_v1",
               kGpuNatives,
               sizeof(kGpuNatives) / sizeof(NativeSymbol)) &&
```

Source `../rive-runtime/src/wasm/wasm_natives_gen.hpp:2139–2147`

```cpp
uint32_t gpuFeatures(wasm_exec_env_t env, uint32_t* out, uint32_t outCount)
{
    WasmScriptingVM* vm = vmFromEnv(env);
    if (outCount != 0 && !wasm_runtime_validate_native_addr(wasm_runtime_get_module_inst(env), (void*)out, (uint64_t)outCount * 4))
    {
        return {};
    }
    return gpuFeaturesImpl(vm, out, outCount);
}
```

The browser has another boundary. The game and the web runtime can have separate memories. The generated JavaScript wrapper stages the array, calls the runtime and copies results back. Its `finally` block runs even if a call fails. This is a temporary transfer. The returned resource numbers used by other calls can live much longer.

Source `../rive-runtime/src/wasm/web/rive_scripting_pre.js:1143–1155`

```js
        'rive_gpu_v1': want('rive_gpu_v1') && {
            'features': (out, outCount) => {
                const mark = stackSave();
                let out_p = 0;
                try {
                    out_p = stageIn(out, outCount * 4);
                    const ret = calls.rive_gpu_features(out_p, outCount);
                    copyOut(out_p, out, outCount * 4);
                    return ret;
                } finally {
                    unstage(out_p, outCount * 4);
                    stackRestore(mark);
                }
```

A build must enable both `RIVE_CANVAS` and `RIVE_ORE` to take the full implementation at line 3586. Ore is the runtime's graphics interface here. Lines 3653–3665 first ask the factory for an Ore context. They then try the underlying render context. A recording context can represent a device elsewhere.

Source `../rive-runtime/src/wasm/wasm_scripting_vm.cpp:6865–6869`

```cpp
#else
// Builds without the canvas renderer keep the namespace linkable; scripts
// see the same nil/no-op surface the Luau backend presents there.
uint32_t gpuCanvasNewImpl(WasmScriptingVM*, uint32_t, uint32_t) { return 0; }
void gpuCanvasReleaseImpl(WasmScriptingVM*, uint32_t) {}
```

**Key insight.** A module can link successfully even if the host cannot draw its field. The alternate implementation keeps the function names available. A zero return from a constructor is different from a missing import. Check the returned handle, the selected context and the first reported error before investigating camera math.

```mermaid
flowchart TD
    A[Game imports a named function] --> B{Host}
    B --> C[Native wrapper with execution environment]
    B --> D[Browser stages guest data]
    D --> E[Web wrapper with machine handle]
    E --> F[Shared implementation]
    C --> F
    F --> G{Canvas and Ore build?}
    G -->|No| H[Zero result or empty operation]
    G -->|Yes| I[Resolve typed objects and check arguments]
    I --> J[Record or issue graphics work]
    I --> K[Reject or report error]
```

## Keep a handle distinct from the object it names

A handle works like a numbered ticket. The host keeps the actual object. It must know both the number and what kind of object the caller expects. A texture and a sampler can never substitute for each other merely because both arguments are integers.

The low 24 bits store a slot number plus one. The upper bits carry a generation, a counter that changes when the slot is released. The zero slot value is reserved. Suppose slot zero currently has generation two. Its handle is `2 × 16,777,216 + 1 = 33,554,433`. At generation three the same slot produces a different number.

Source `../rive-runtime/src/wasm/wasm_scripting_vm.cpp:16116–16120`

```cpp
  slots[slot].tag = tag;
  slots[slot].ffiTypeId = 0;
  slots[slot].object = object;
  // Handle 0 is never valid; slots bias by one.
  return ((slot + 1) & 0xffffff) | ((uint32_t)slots[slot].generation << 24);
```

Source `../rive-runtime/src/wasm/wasm_scripting_vm.cpp:16134–16147`

```cpp
void* WasmScriptingVM::HandleTable::resolve(uint32_t handle, Tag tag) const
{
  uint32_t slot = (handle & 0xffffff);
  if (slot == 0 || slot > slots.size())
  {
    return nullptr;
  }
  const Slot& entry = slots[slot - 1];
  if (entry.tag != tag || entry.generation != (uint8_t)(handle >> 24))
  {
    return nullptr;
  }
  return entry.object;
}
```

For a second check, pass the right number with the wrong tag. The lookup returns null. Even a mistyped release leaves the real entry intact. Lines 16166–16196 increment the generation using seven bits. Bit 31 marks shared identifiers. A wrap sends the slot to a retirement queue. A bounded queue delays reuse. It cannot promise a globally unique number forever.

## Select a shader the host can run

| Import | Lines | Contract |
|---|---|---|
| `features` | 3924–4051 | Write a supported prefix of the capability array. Return the number written or a status. |
| `shader_target` | 5715–5720 | Ask which shader representation the context expects. Without a context this returns the WebGPU Shading Language target. |
| `shader_asset_id` | 5776–5784 | Find a file shader relative to an object and name. Return its asset identifier or zero. |
| `shader_asset_bytes` | 5722–5774 | Probe the encoded shader bundle length. Copy the whole bundle when enough space exists. |
| `shader_module_from_asset` | 5834–5924 | Select the module containing a numbered entry for the active target and create a shader module handle. |

The target fallback alone cannot prove that a device exists. A feature query needs at least 19 words. A missing context or undersized array returns zero. An unknown recorded feature set returns all bits set. That is 4,294,967,295 as an unsigned number. Treat it as a special result before interpreting any count.

Source `../rive-runtime/src/wasm/wasm_scripting_vm.cpp:3927–3936`

```cpp
  if (vm == nullptr || oreContext == nullptr || outCount < 19)
  {
    return 0;
  }
  // With ReplayCaps a recording context answers from shipped data; an
  // unknown snapshot must raise module-side instead of guessing.
  if (!oreContext->featuresKnown())
  {
    return ~0u;
  }
```

The current response can reach 43 words. Earlier clients can ask for less. For example, slot 19 stores the required alignment of a uniform buffer offset. Slots start at zero, so a 19-word array cannot contain that field. A 22-word array gets only the complete 21-word prefix before the compute fields.

Source `../rive-runtime/src/wasm/wasm_scripting_vm.cpp:3957–3972`

```cpp
  // Guests built before the alignment field ask for 19.
  if (outCount < 20)
  {
    return 19;
  }
  out[19] = f.minUniformBufferOffsetAlignment;
  if (outCount < 21)
  {
    return 20;
  }
  out[20] = f.multisampledTextureRead ? 1 : 0;
  // Guests built before compute ask for 21.
  if (outCount < 29)
  {
    return 21;
  }
```

The shader byte query distinguishes an empty scoped lookup during a size probe from an ordinary zero length. Avoid allocating an array from that sentinel. Tools can register replacement bundles before checking the file contents. See lines 5756–5773 and 5905–5918. The file identifier alone cannot establish which bytes the editor used.

Source `../rive-runtime/src/wasm/wasm_scripting_vm.cpp:5730–5739`

```cpp
  // Only to a size probe: a call with room reads the result as a length.
  if (rstb.empty() && outCount == 0 && !leadingScope(name).empty())
  {
    return UINT32_MAX;
  }
  if (rstb.size() <= outCount)
  {
    memcpy(out, rstb.data(), rstb.size());
  }
  return (uint32_t)rstb.size();
```

A bundle can contain several entry points. An entry point is a named function that begins a stage of the shader. The native visitor checks whether the requested entry falls in the range of each module. With first entry 4 and count 3, entries 4, 5 and 6 match. Entry 7 belongs elsewhere. Known incompatible storage texture requirements can reject the module before compilation at lines 5843–5849.

Source `../rive-runtime/src/wasm/wasm_scripting_vm.cpp:5850–5864`

```cpp
  ore::visitShaderAssetModules(
      oreContext->shaderTarget(),
      asset,
      [&](const ore::ShaderModuleDesc& desc,
          uint32_t first,
          uint32_t count,
          const std::vector<ore::RstbEntryView>& views) {
        if (entry < first || entry - first >= count)
        {
          return true;
        }
        handle = mintShaderModule(vm, oreContext, desc);
        return false;
      },
      !oreContext->featuresKnown() || oreContext->features().computeShaders);
```

## Allocate data and choose what can change

| Import | Lines | Contract |
|---|---|---|
| `buffer_new` | 5043–5128 | Decode usage flags, size, immutability and optional initial bytes. Initial data must be absent or fill the buffer. |
| `buffer_update` | 5130–5198 | Write a range of bytes at a destination offset. Preserve the host's index and argument bookkeeping. |
| `texture_new` | 5259–5310 | Decode dimensions, format, layers, levels, sample count and usage. Validate before asking Ore to create storage. |
| `texture_view_new` | 5657–5705 | Select the texture dimension, aspect, resolution levels and layers for a particular use. |
| `sampler_new` | 5598–5650 | Check filtering, edge handling and optional comparison. Create the sampling rules separately from the image. |
| `image_view` | 4178–4245 | Turn a Rive image into a texture view suitable for sampling, immediately or through a recorded reference. |

Think of a texture as a book of pictures. A view says which pages to use. A sampler says what to do when the requested location falls between two pixels. Separate objects let the same picture supply both a smooth distant background and a nearest-pixel inspection view. In the sampler description, all ones disables comparison. See lines 5626–5629.

A mesh rarely needs new rest positions. A camera can move every frame. An immutable vertex buffer and a small writable uniform buffer fit those different lifetimes. The [native exercise](16-wgpu.md) uses 304 bytes of changing state. The original import list does not establish the original buffer size.

Source `../rive-runtime/src/wasm/wasm_scripting_vm.cpp:5141–5148`

```cpp
  auto host = static_cast<HostGpuBuffer*>(vm->handles().resolve(
      handle,
      WasmScriptingVM::HandleTable::Tag::gpuBuffer));
  if (host == nullptr || host->immutable || dataCount == 0 ||
      uint64_t(dstOffset) + dataCount > host->buffer->size())
  {
    return;
  }
```

For that teaching buffer, a four-byte write starting at byte 300 ends exactly at 304 and fits. Starting at byte 301 exceeds the allocation. The early return leaves the old state in place. A storage update at byte 1 with four bytes can fit but fail the separate alignment rule. That case raises a module error. Readback buffers also reject writes.

Source `../rive-runtime/src/wasm/wasm_scripting_vm.cpp:5155–5162`

```cpp
  const bool storage = host->buffer->gpuOwned();
  // WebGPU copies whole words, so every backend holds a script to them.
  if (storage && ((dstOffset | dataCount) & 3) != 0)
  {
    vm->raiseModuleError(
        "GPUBuffer.update: a storage buffer is updated in whole 4 byte words");
    return;
  }
```

Lines 5170–5197 show why the host sometimes snapshots supplied bytes. Index tracking can refuse an update while a pass needs the old bounds. The tracking code sees those bytes first. A device update can itself fail for a storage buffer, so the argument mirror changes only after that update succeeds.

The image path distinguishes a canvas, an existing renderer texture, a recorded image and an image supplied by another owner. Lines 4196–4237 use the host image dimensions. The width and height arguments in the function signature do not resize the picture.

## Decide which picture receives the draw

| Import | Lines | Contract |
|---|---|---|
| `canvas_new` | 3698–3730 | Create a canvas with its color view, or a placeholder if either dimension is zero. |
| `canvas_color_view` | 3737–3768 | Return a rendering view and write width, height, format and sample count into four output words. |
| `canvas_resize` | 3791–3831 | Allocate replacement storage and its view for a positive size. Update the canvas and return a new view handle. |
| `canvas_image` | 3770–3789 | Give the two-dimensional renderer an image handle retaining the backing canvas. |
| `target_view` | 3833–3879 | Ask a recording host for its exposed render target. Reuse the current handle if it still names the same view. |

A hidden layout can have zero width. With a valid factory the placeholder still gets a handle. A color-view request with an available context reports zero dimensions and returns zero until backing exists. Never treat that placeholder as a ready attachment.

Source `../rive-runtime/src/wasm/wasm_scripting_vm.cpp:3704–3711`

```cpp
  // Like the Luau lane, a zero size gives a canvas without backing that
  // resize allocates once the layout size is known.
  if (width == 0 || height == 0)
  {
    return vm->handles().mint(
        WasmScriptingVM::HandleTable::Tag::gpuCanvas,
        new HostGpuCanvas{});
  }
```

A resize builds the replacement before changing the wrapper. Failure to create the new canvas or wrap its texture leaves the previous pair intact. On success, rebuild bindings that used the previous view. Obtaining a fresh view cannot rewrite another object's stored references.

Source `../rive-runtime/src/wasm/wasm_scripting_vm.cpp:3817–3829`

```cpp
  auto colorView = oreContext->wrapCanvasTexture(canvas.get());
  if (colorView == nullptr)
  {
    return 0;
  }
  host->canvas = std::move(canvas);
  host->colorView = std::move(colorView);
  props[0] = host->canvas->width();
  props[1] = host->canvas->height();
  props[2] = (uint32_t)oreContext->canvasTargetFormat();
  props[3] = 1;
  return vm->handles().mint(
      WasmScriptingVM::HandleTable::Tag::gpuTextureView,
```

The image wrapper holds both the render image and its source canvas. That explains how a later sampling operation can identify the source. It also explains why releasing the original ticket need not immediately destroy the image.

Source `../rive-runtime/src/wasm/wasm_scripting_vm.cpp:3784–3788`

```cpp
  return vm->handles().mint(
      WasmScriptingVM::HandleTable::Tag::image,
      new HostImage{
          ref_rcp(static_cast<RenderImage*>(host->canvas->renderImage())),
          host->canvas});
```

The direct host target has a stricter contract. A nonrecording context, a host that hides its target or an undersized result array returns zero without writing properties. A recording host with a temporarily absent view instead writes zero dimensions, a default format and one sample at lines 3841–3848. Check the handle before trusting old dimensions.

## Match the program with its resources

A layout lists the slots a shader expects. A bind group puts actual resources into those slots. For example, the remake's `Stadium.wgsl:9–12` asks for match data, two paintings and a sampler. Replacing a painting can require a new group. Updating the bytes of an existing camera buffer can keep the same group.

| Import | Lines | Contract |
|---|---|---|
| `bind_group_layout_from_shader` | 6030–6082 | Use one module, a group number and dynamic uniform slots. The helper passes zero for a second module. |
| `bind_group_layout_from_entries` | 6084–6160 | Combine named vertex and optional fragment entry requirements. A group absent from that map returns zero. |
| `bind_group_new` | 6162–6297 | Decode three arrays for uniform buffers, texture views and samplers. Resolve each resource and build the group. |
| `pipeline_new` | 6369–6659 | Decode shader entries, color targets, vertex layouts, attribute formats, group layouts and fixed graphics state. |

The native wrapper for the first layout call checks a count of four-byte elements at `src/wasm/wasm_natives_gen.hpp:2371–2379`. The group constructor instead takes three byte counts. It rejects an incomplete record before dividing by the record size. Even one extra byte prevents a valid group.

Source `../rive-runtime/src/wasm/wasm_scripting_vm.cpp:6280–6286`

```cpp
  if (uboByteCount % sizeof(*ubos) != 0 ||
      textureByteCount % sizeof(*textures) != 0 ||
      samplerByteCount % sizeof(*samplers) != 0)
  {
    return 0;
  }
  return makeHostBindGroup(
```

The pipeline has a fixed description and a variable byte block. Its lengths include both names, arrays of targets, vertex buffers, attributes and layout handles. The calculation widens the products before summing. It rejects a block shorter than the declared contents. Compare that test with the exact size required by a render pass below.

Source `../rive-runtime/src/wasm/wasm_scripting_vm.cpp:6382–6394`

```cpp
  uint64_t total = uint64_t(podDesc->vertexEntrySize) +
                   podDesc->fragmentEntrySize +
                   uint64_t(podDesc->colorCount) *
                       sizeof(rive_gpu_color_target_v1) +
                   uint64_t(podDesc->vertexBufferCount) *
                       sizeof(rive_gpu_vertex_buffer_layout_v1) +
                   uint64_t(podDesc->attributeCount) *
                       sizeof(rive_gpu_vertex_attribute_v1) +
                   uint64_t(podDesc->bindGroupLayoutCount) * sizeof(uint32_t);
  if (total > blobCount || podDesc->colorCount > ore::kMaxColorAttachments ||
      podDesc->bindGroupLayoutCount > ore::kMaxBindGroups)
  {
    return 0;
```

Lines 6410–6414 report a missing vertex shader explicitly. Lines 6500–6518 check that each buffer consumes only available attributes. Lines 6642–6658 validate the assembled description before compilation. A structurally complete block can still specify a combination the device cannot use.

## Record the pass and issue a draw

| Import | Lines | Contract |
|---|---|---|
| `pass_begin` | 4053–4176 | Resolve color and optional depth attachments. Check operations and start a recorded pass. |
| `pass_set_pipeline` | 4328–4369 | Install a pipeline and flush groups recorded before it. An empty pipeline clears readiness. |
| `pass_set_bind_group` | 4545–4626 | Check group number, resource compatibility and dynamic offsets. Hold early groups until the first pipeline. |
| `pass_set_vertex_buffer` | 4437–4488 | Attach geometry by slot and byte offset. Record the binding for later draw checks. |
| `pass_set_index_buffer` | 4490–4543 | Select unsigned 16-bit or 32-bit indices and bind the buffer with its bounds. |
| `pass_draw` | 4683–4712 | Check vertex and instance ranges and issue a nonindexed draw. |
| `pass_draw_indexed` | 4759–4827 | Check index and instance ranges, signed base vertex and index reach. Issue a direct or guarded indirect draw. |
| `pass_finish` | 4997–5019 | Finish an open render pass and clear its tracked bindings. Keep the wrapper until release. |

A pass description supplies the number of color attachments. Each attachment describes where pixels go and whether to keep, clear or discard values. A label can follow the records. The runtime accepts older descriptors without the later optional fields. An extra undeclared byte in the block still fails.

Source `../rive-runtime/src/wasm/wasm_scripting_vm.cpp:4076–4081`

```cpp
  const uint64_t colorBytes = uint64_t(podDesc->colorCount) *
                              sizeof(rive_gpu_pass_color_attachment_v1);
  if (colorBytes + labelSize != blobCount)
  {
    return 0;
  }
```

After parsing, the runtime validates multiview and attachment compatibility. A refused pass can return zero without an error. If Ore supplied an error, the rejection helper reports it to the module. Inspect this distinction when a scene disappears without a diagnostic.

Source `../rive-runtime/src/wasm/wasm_scripting_vm.cpp:4163–4174`

```cpp
  oreContext->clearLastError();
  auto pass = ore::cmd::beginRecordedRenderPass(*oreContext, desc);
  if (pass == nullptr)
  {
    // A pass refused without an error drops, like one with no target.
    return oreContext->lastError().empty()
               ? 0
               : gpuRejected(vm, oreContext, "beginRenderPass");
  }
  auto* host = new HostGpuPass{std::move(pass)};
  host->drawBindings.setPass(host->pass.get());
  host->drawBindings.setAttachments(desc);
```

```mermaid
flowchart TD
    A[Valid pass attachments] --> B[Begin pass]
    B --> C{Group supplied before pipeline?}
    C -->|Yes| D[Check and defer group]
    D --> E[Set pipeline and flush early groups]
    C -->|No| E
    E --> F[Supply remaining bindings and geometry]
    F --> G{Indexed draw?}
    G -->|Yes| H[Check index buffer and reach]
    G -->|No| I[Check vertex range]
    H --> J[Record draw]
    I --> J
    J -->|More objects| F
    J --> K[Finish pass]
    K --> L[Use canvas image in a later draw]
    K --> M[Release pass wrapper]
```

This is one valid route for a canvas. A fullscreen triangle generated from vertex numbers can need no vertex buffer. An indexed player mesh needs an index buffer. The diagram shows a successful path once the appropriate resources exist.

### Why a valid handle can still fail

A dynamic offset moves the start of a bound range without replacing the group. The wrapper at lines 4561–4578 converts a byte count to whole words. The private validator then checks group limits, matching group identity, number of offsets and alignment. When ranges can be paired, it checks their ends too.

Source `../rive-runtime/renderer/src/ore/ore_bind_group_layout.cpp:2238–2243`

```cpp
    if (paired)
    {
      const auto& range = ranges[i];
      if (uint64_t(offsets[i]) + range.offset + range.size > range.bufferSize)
      {
        snprintf(
```

Try a 1024-byte buffer, a static offset of 64 and a 304-byte range. Assume a device alignment of 256 for the dynamic part. Adding 512 ends at 880. Adding 768 ends at 1136. Both dynamic offsets meet alignment. Only the first fits. Adding 128 would fit but fail alignment. These are illustrative numbers.

The geometry check at `renderer/src/ore/ore_bind_group_layout.cpp:2275–2312` verifies declared usage, starting offset and alignment. The vertex call passes alignment one at lines 4458–4464 of the virtual machine source. The index call uses the width of the chosen index. A 16-bit index at byte two can pass that test. A 32-bit index there cannot.

A draw can still exceed the bound data. Picture six indices and four vertices. A request for three indices starting at four needs positions 4, 5 and 6. Position 6 is already outside the list. With valid positions 3, 4 and 5, the stored values might still refer to vertex 9. That is a different error.

Source `../rive-runtime/renderer/include/rive/renderer/ore/ore_draw_bindings.hpp:191–203`

```cpp
    if (m_indexBuffer == nullptr)
      return refuse(outError, "no index buffer is set");
    if (m_pipeline == nullptr || indexCount == 0 || instanceCount == 0)
      return true;
    const uint64_t last = uint64_t(firstIndex) + indexCount;
    if (last > indicesHeld())
    {
      return refuse(
          outError,
          "the draw reads up to index %llu of an index buffer that holds %llu",
          static_cast<unsigned long long>(last),
          static_cast<unsigned long long>(indicesHeld()));
    }
```

The runtime always has to distinguish the index positions from the vertex numbers inside them. The extent of its own additional checks depends on authoring mode and whether the device already bounds draws.

Source `../rive-runtime/renderer/include/rive/renderer/ore/ore_draw_bindings.hpp:54–60`

```cpp
inline bool boundsScriptDraws(
    const Context& context,
    bool authoring = kAuthoring)
{
  return authoring ||
         !(context.featuresKnown() && context.features().boundsDraws);
}
```

For tracked script-written data, lines 236–258 of that header check written bytes and index extremes after the signed base vertex. The extrema come from the buffer. The selected range determines which bytes must have been written. For GPU-written indices, the host may lack those values. In the guarded route at virtual machine lines 4714–4818 it requests bounded indirect arguments. The device reads the checked arguments from another buffer. If that protection cannot be established, the helper reports the failure. An internal indirect draw can therefore appear even though this module imports no indirect draw function.

## Finish, release and diagnose missing output

Finishing records the end of the work. Releasing deletes a typed host wrapper. Device completion determines when the underlying storage can be recycled. [The lifetime chapter](13b-threading.md) separates these events.

Source `../rive-runtime/src/wasm/wasm_scripting_vm.cpp:5010–5019`

```cpp
  if (host->pass != nullptr && !host->pass->isFinished())
  {
    host->pass->finish();
  }
  if (host->compute != nullptr)
  {
    host->compute->finish();
  }
  host->drawBindings.clear();
}
```

The export contains `__riveUtf16Strings`. The runtime recognizes it at lines 19145–19148. The live-pass helper uses that same compatibility flag at lines 4266–4287. Consequently a drawing command against a finished but still held render pass reaches an explicit error in this implementation. Calling finish twice on that render pass instead encounters the finished check above.

Source `../rive-runtime/src/wasm/wasm_scripting_vm.cpp:4282–4286`

```cpp
  if (host->pass != nullptr && host->pass->isFinished())
  {
    vm->raiseModuleError("render pass expired: it was already finished");
    return nullptr;
  }
```

All ten GPU release imports use `releaseHostHandle`. This helper asks for the matching tag before touching the object.

Source `../rive-runtime/src/wasm/wasm_scripting_vm.cpp:2081–2093`

```cpp
void releaseHostHandle(
    WasmScriptingVM* vm,
    uint32_t handle,
    WasmScriptingVM::HandleTable::Tag tag)
{
  void* object = vm != nullptr ? vm->handles().resolve(handle, tag) : nullptr;
  if (object == nullptr)
  {
    return;
  }
  deleteHostObject(vm, tag, object);
  vm->handles().release(handle, tag);
}
```

| Import | Lines | Wrapper tag to release |
|---|---|---|
| `pass_release` | 5021–5024 | `gpuPass` |
| `bind_group_release` | 6361–6367 | `gpuBindGroup` |
| `pipeline_release` | 6661–6664 | `gpuPipeline` |
| `bind_group_layout_release` | 6022–6028 | `gpuBindGroupLayout` |
| `shader_module_release` | 5943–5949 | `gpuShaderModule` |
| `sampler_release` | 5652–5655 | `gpuSampler` |
| `texture_view_release` | 5707–5713 | `gpuTextureView` |
| `texture_release` | 5427–5430 | `gpuTexture` |
| `buffer_release` | 5254–5257 | `gpuBuffer` |
| `canvas_release` | 3732–3735 | `gpuCanvas` |

The order in this table is a useful cleanup checklist. Actual lifetime follows references. The image obtained from a canvas uses the separate `rive_image_v1.release` import. Its registration is in `src/wasm/wasm_natives_gen.hpp:4236–4240`. Releasing the canvas handle cannot release that second handle on the caller's behalf.

For a port, log the first failed operation, expected resource type, incoming count and units. Distinguish a missing object, a silently skipped write and an explicit module error. The rejection helper prefers the backend's own diagnostic if it already names the call. Otherwise it supplies the missing context.

Source `../rive-runtime/src/wasm/wasm_scripting_vm.cpp:3674–3680`

```cpp
  const std::string& error = context->lastError();
  std::string message = error.empty() ? std::string(what) + ": creation failed"
                        : context->lastErrorNamesCall()
                            ? error
                            : std::string(what) + ": " + error;
  vm->raiseModuleError(message.c_str());
  return 0;
```

A field that renders once and freezes suggests checking writable state and the update range. A blank resized field suggests checking the new backing view and its dependent groups. A missing final overlay suggests checking pass completion and image handoff. Each is a testable hypothesis. None of these symptoms proves a particular failure in the supplied game.

**Next step.** Compare [the browser host](06-web-host.md) with [the Rust drawing program](16-wgpu.md). Trace one result from canvas creation through the first successful indexed draw and its later image composite.
