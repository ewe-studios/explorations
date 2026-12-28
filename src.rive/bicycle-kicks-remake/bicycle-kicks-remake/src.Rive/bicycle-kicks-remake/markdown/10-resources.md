# Follow the Park image and Forward shader from file to screen

Opening a file and seeing a picture are two separate milestones. Rive can return a valid file while the browser still decodes a park photograph. The graphics processing unit (GPU) needs a texture before a shader can read the pixels. A texture holds the picture for drawing. A shader is a small program that can look up colors in that picture. Even a perfect image cannot rescue a missing shader module. This chapter shows how to tell those cases apart.

Start with [the browser host](06-web-host.md) to see how a session reaches the importer. See [the shader study](03-shaders.md) for the math inside the programs. Paths below start at the sibling checkout named in each section. All byte positions count from zero in the supplied 10,031,746 byte export.

## Read two consecutive records together

In `build/inventory.txt` lines 3–24, each asset announcement has a following contents record. An asset gives other objects a way to refer to a resource. The contents supply its encoded bytes. In this export, the Park record starts at position 2,409,733. Its contents record begins nine bytes later and declares 978,434 bytes of payload. Expect record headers between the start of a contents record and its payload.

The first six payload bytes are `ff d8 ff e0 00 10`. Those bytes fit a Joint Photographic Experts Group (JPEG) image header. They tell us nothing about the texture dimensions or the number of pixels the screen will display. The extracted `build/Park.jpg` measures 2,172 pixels across and 724 down. Multiply these numbers to count the little colored squares in the picture. At one byte each for red, green, blue and opacity, the base level needs 6,290,112 bytes. This estimate excludes alignment and smaller copies used for distant views.

The game also carries two assets called Forward. One is an opaque block of 814,198 bytes. The other is a shader asset of 1,054,750 bytes at lines 121–122. A diagnostic keyed only by name could mix their sizes or associate a failed program with the geometry data. Record the asset type alongside its name.

## Who takes responsibility for the data?

In `rive-runtime/src/importers/file_asset_importer.cpp` lines 21–27, the importer keeps the contents for later. Moving a unique pointer transfers responsibility for freeing that object.

```cpp
assert(!m_content);
m_content = std::move(contents);
```

When the importer resolves the reference, it offers a view of the bytes to a loader. A view gives access without transferring ownership. The loader can make its own durable copy if it needs the bytes later. Lines 39–43 end the search at the first claim.

```cpp
if (m_fileAssetLoader != nullptr &&
    m_fileAssetLoader->loadContents(*m_fileAsset, bytes, m_factory))
{
  return StatusCode::Ok;
}
```

Lines 45–51 show why a file can open with a missing picture. If nobody claims the asset, the importer tries embedded data when available. It does not propagate the decoder's return value here.

```cpp
else if (bytes.size() > 0)
{
  m_fileAsset->decode(m_content->bytes(), m_factory);
}
```

> **Key insight.** A successful resolve means the importer can continue. To know if a resource is usable, observe the decoder and the consumer that needs it.

```mermaid
flowchart TD
    A[Asset record] --> B[Retain optional contents]
    B --> C{Loader claims asset?}
    C -->|Yes| D[Loader owns completion]
    C -->|No| E{Embedded bytes?}
    E -->|Yes| F[Ask asset to decode]
    E -->|No| G[Leave unresolved]
    D --> H[Importer can continue]
    F --> H
    G --> H
```

The web wrapper in `rive-wasm/wasm/js/webgpu_renderer.js` lines 327–349 assembles the custom loader first, then the optional content delivery network (CDN) loader. The latter runs by default unless the caller sets `enableRiveAssetCDN` to false. The fallback list in `wasm/js/shared.js` lines 195–202 stops immediately on a claim.

```js
for (let loader of this.loaders) {
  if (loader.loadContents(assetAddress, bytes)) {
    return true;
  }
}
return false;
```

The CDN loader at lines 158–181 declines an empty identifier. With an identifier, it starts an asynchronous request and reports success before the response arrives.

```js
const session = this._session ?? null;
httpGetAsync(asset.cdnBaseUrl + "/" + cdnUuid, (res) => {
  asset.decode(new Uint8Array(res.response), session);
});
return true;
```

The callback requires a completed request with status 200 at lines 169–172. A failed request cannot rewind the original loader loop. For an offline test, start with a cold browser cache, disable external requests and log each claim. A custom loader that merely observes the embedded Park image should decline the claim. Otherwise the observer itself can prevent the default decoder from running.

## What survives an asynchronous image decode?

The WebGPU bindings execute some JavaScript directly from C++ via Emscripten. In `rive-wasm/wasm/src/bindings_webgpu.cpp` lines 246–256, a typed array reads the requested range from WebAssembly memory. The destination array owns a separate copy.

```js
var copy = new Uint8Array(length);
copy.set(new Uint8Array(wasmMemory.buffer, bytes, length));
```

The binding stores a browser Blob under an image identifier (ID). A Blob here means a browser object holding bytes. The later section about Rive's BlobAsset concerns a different object. The copy lets the browser finish reading even if the original allocation gets reused.

At lines 268–293 the browser starts `createImageBitmap` with premultiplied alpha. For a half-transparent red pixel, the stored red component carries half the original amount. A compositor that multiplies again will make the edge too dark. This matters especially for transparent lettering. An opaque JPEG has full alpha.

A user might close the scene before decode finishes. The completion handler checks whether anyone still wants this image.

```js
if (!blobs.has(imageID))
{
    bitmap.close();
    return;
}
```

On an active failure the callback reports zero width and height. On success the bitmap waits for upload. Lines 296–302 copy its rectangular extent into a WebGPU texture.

```js
WebGPU.getJsObject(queue)["copyExternalImageToTexture"](
    {"source" : bitmap},
    {"texture" : WebGPU.getJsObject(texture), "premultipliedAlpha" : true},
    [ bitmap.width, bitmap.height ]);
```

The queue orders work for a GPU device. Submitting a copy does not tell us when the display will show its result. The code also checks a per-device dimension limit at lines 477–481. One oversized side can fail even if the compressed file fits in a few kilobytes.

```cpp
const uint32_t maxSize = renderContext->platformFeatures().maxTextureSize;
return width <= maxSize && height <= maxSize;
```

For the page path, see `WebGPURenderImage::decodedOnPage` at lines 620–648 and `prepOnThisThread` at lines 1690–1727. A successful decode can wait for a renderer. An oversized image records a null result for that device and releases the source. An ordinary upload failure keeps the source for another attempt.

```cpp
if (!fitsDevice(renderContext, m_Width, m_Height))
{
    m_page = {generation, nullptr};
    releaseSource();
    return nullptr;
}
```

An upload record keeps a generation number and a render image at lines 471–475. Include that generation in logs when diagnosing a device change. A texture created for one device cannot simply be handed to a replacement. Lines 304–327 and 499–505 distinguish closing temporary bitmap pixels from forgetting the image entirely.

```mermaid
sequenceDiagram
    participant I as Page image decoder
    participant B as Browser
    participant R as Render image
    participant G as GPU queue
    I->>B: Copy compressed bytes under image ID
    B->>B: Decode asynchronously
    alt Image forgotten
        B->>B: Close late bitmap
    else Decode fails
        B->>R: Report zero dimensions
    else Ready
        B->>R: Report width and height
        R->>R: Wait for a current renderer if necessary
        R->>R: Check device limits for first upload
        alt Too large
            R->>R: Remember refusal for this device
            R->>B: Close temporary bitmap
        else Upload succeeds
            R->>G: Copy bitmap into texture
            R->>B: Close temporary bitmap
        else Upload returns null
            R->>R: Keep source for retry
        end
    end
```

The diagram follows the first upload on the page. In a build with `RIVE_WEBGPU_REPLAY_WORKER`, a shared image can also use a separate worker thread. Lines 332–405 show how that worker decodes its own copy. The page can defer its decode until it needs to draw.

## What changes when raw data changes?

The runtime can keep arbitrary bytes without interpreting them as a picture. In `rive-runtime/src/assets/blob_asset.cpp` lines 16–21 the initial decoder takes the array by move. At lines 25–30 replacement takes a view, copies its range and changes two identifiers.

```cpp
m_bytes = SimpleArray<uint8_t>(bytes.data(), bytes.size());
m_bytesId = nextBytesId();
m_version++;
```

A cache holding an earlier upload can compare identities to detect stale data. Replacing the same number of bytes still changes the identity. A cache keyed by length alone could reuse an old player pose. This example explains the hazard without assuming the game's own cache policy. For the script-facing read path, follow `readBlobBytes` in `src/wasm/wasm_scripting_vm.cpp` lines 12408–12479.

The two read operations have different return values. For a 12-byte asset, `blobAssetBytesImpl` with space for five returns 12 and writes nothing. It reports the space needed. In contrast, `blobAssetReadImpl` at offset 9 with space for five copies three and returns three. Both return zero for a missing or empty asset. A partial read at or beyond the end also returns zero.

```cpp
uint32_t count = (uint32_t)std::min<size_t>(capacity, bytes.size() - offset);
memcpy(out, bytes.data() + offset, count);
return count;
```

## Locate the actual Forward program

A shader asset bundles programs for several graphics targets. In `rive-runtime/src/assets/shader_asset.cpp` lines 11–29 the decoder reads the outer content header before it accesses the bundle.

```cpp
SignedContentHeader envelope(std::move(data));
if (!envelope.isValid())
{
  return false;
}
auto inner = envelope.content();
```

In scripting builds, header validity and permission to use a shader are separate checks. The runtime can check embedded assets together when it reaches the file signature. See `ShaderAsset::admit` and `logRefusal` at lines 80–108. A true return can mean the runtime deferred indexing. If the signature check still fails when required, the shader remains unavailable.

```cpp
if (m_indexed || !accepted())
{
  return true;
}
m_indexed = index();
return m_indexed;
```

The bundle begins with the little-endian integer `0x52535442`. Reading its bytes in file order gives `BTSR`. Lines 110–164 read the version and counts, then nine bytes per variant. Each descriptor gives one target byte, four offset bytes and four size bytes. The offsets refer to a data region that starts after all the metadata.

Lines 165–178 read each section header and check the declared length against the available range.

```cpp
uint8_t tag = p[0];
uint16_t length = (uint16_t)(p[1] | (p[2] << 8));
p += 3;
if (p + length > end)
{
  return false;
}
```

An offset counts bytes from a starting point. The code reads the least significant byte first, which is what little-endian means. For example, the two bytes `04 00` give 4 plus zero times 256. The parser requires version 4. It skips unknown section tags and rejects a program that extends beyond the bundle (lines 179–237).

Each of the four supplied bundles has version 4, thirteen descriptors and three metadata sections. For Forward, start at 7,045,714. Add eight header bytes and 117 descriptor bytes. Then add three section headers of three bytes each and payload lengths 85, 47 and 5. The data region starts 271 bytes later at 7,045,985. Its first descriptor has relative offset zero. The target mapping in `renderer/include/rive/renderer/ore/ore_context.hpp` lines 50–58 identifies target zero as WGSL, the WebGPU shading language.

```cpp
enum class ShaderTarget : uint8_t
{
  wgsl = 0,
  glsl = 1,
  msl = 2,
  hlsl = 3,
  spirv = 5,
};
```

| Program | Bundle position | Data position | First target zero size in bytes |
|---|---:|---:|---:|
| Forward | 7,045,714 | 7,045,985 | 132,618 |
| Optics | 8,100,483 | 8,100,989 | 17,533 |
| Pitch | 8,254,480 | 8,254,850 | 113,770 |
| Viewfinder | 9,023,940 | 9,024,163 | 33,538 |

These positions apply to this export alone. A new font earlier in the file could shift every position. Recompute them from the matching contents records and section lengths. The table identifies stored programs. It cannot establish which program ran on a given frame.

The scripting bridge in `src/wasm/wasm_scripting_vm.cpp` lines 5895–5924 checks the graphics context, finds a shader by type and name, then asks for a specific entry. A missing context gives a zero handle. With `WITH_RIVE_TOOLS`, the editor can supply a bundle by name before the file lookup result takes effect. Without that override, a missing file asset also gives zero.

```cpp
if (fileAsset == nullptr)
{
  return 0;
}
return mintAssetEntryModule(vm, oreContext, *fileAsset, entry);
```

The release path starts at line 5943. Keep the lifetime of this handle separate from the file's stored program bytes. Multiple uses of a file need not have identical GPU resources.

## Close the last viewer safely

In `rive-wasm/js/src/rive.ts` lines 2386–2409 and 2595–2605, file cleanup releases the native reference and eventually deletes the session. The release order matters when graphics resources need a current graphics context.

```ts
this.fileFinalizer?.release();
this.file?.unref();
this.fileFinalizer = null;
this.file = null;
```

The caller decrements the reference count. At zero or below, cleanup removes listeners, releases the file, destroys bindable artboards, deletes the session and marks the file destroyed. The comment at lines 2398–2400 warns that a direct cleanup call can delete a session while an instance still draws. Stop drawing and dispose dependent players before releasing the shared file. Test two players with the same file and close one. The second should still draw. Then close the last viewer during a slow decode and check for a late callback. These exercises isolate different ownership mistakes.

Continue with [bone and mesh deformation](10a-rigging.md) to see what a renderer can do with the data it has loaded.
