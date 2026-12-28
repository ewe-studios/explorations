# Follow a call from the game to its host

A player taps a name box. How does the game learn where that box is? Imagine two children on opposite sides of a wall. Each has a sheet of squared paper. One calls out “write four numbers starting at square 128.” Writing on the other sheet at square 128 would change nothing on the caller's page. Someone must carry the numbers back.

A WebAssembly module is a compiled program. The **guest** here is the game. The **host** supplies services such as text layout and drawing. On the browser path studied below, the guest and the engine have separate memory. A number identifying a location belongs to one of those memories. A **handle** is different. It identifies an object the host keeps in a table. A handle can expire even when the number is still in a variable.

[Open the offline runtime reference](../media/atlas/index.html). It starts with node_bounds. Choose Browser to see the copy. Choose Native to see how the engine measures. Choose C declaration to see the agreement both sides must keep. Select Source symbols and search for scriptedNodeBounds to go one step deeper. Each result shows the file and line. The buttons at the top and bottom of a source section expose more lines.

## Check the shape of a request before running anything

The supplied file contains 149 distinct function imports in 21 groups. The sibling runtime describes 519 operations in 32 groups. The difference of 370 operations matters. A runtime feature can exist without appearing in this game. Conversely, a function can appear in the imported set because a support library contains a cleanup path. That alone cannot tell us whether a player ever used it.

The [file investigation](04b-integration.md) identifies the module bytes. The check below parses two lists. The type section contains lists of input and output types. The import section supplies each group name, operation name and a number pointing into that type list. A separate Node check asks the WebAssembly engine for the names in order. Neither check instantiates the game.

```sh
python3 design/check_bindings.py
node design/check_bridge.mjs
```

Run from the remake root with Python 3, Node and the adjacent runtime checkout. The first command compares six generated artifacts byte for byte with the local generator's output. These are the public C header, two native binding headers, two browser import files and the contract identifier. The full upstream generator also expects a separate compiler tree named rasc. Its lane-export check is outside this experiment. The second command runs the actual browser adapter with a small substitute for the host. The expected final lines report 519 operations and a passing bridge check.

Read the type list like a seating plan. In this module i32 reserves one 32-bit integer slot. A handle, a length and a guest address can all arrive in that shape. The C declaration tells them apart. The letter f marks a floating point number. A value such as 0.25 fits an f32 slot. The browser can carry a longer time value through an f64 slot. Matching slot counts and types establishes compatibility at that boundary. It cannot tell us whether an integer refers to a live node or whether a clock value uses seconds.

`../rive-runtime/src/wasm/idl/generate.py:138–167`

```python
def c_params(params):
    out = []
    for p in params:
        kind = p['kind']
        if kind in ('u32', 'handle'):
            out.append('uint32_t ' + p['name'])
        elif kind == 'i32':
            out.append('int32_t ' + p['name'])
        elif kind == 'f32':
            out.append('float ' + p['name'])
        elif kind == 'f64':
            out.append('double ' + p['name'])
        elif kind == 'buf':
            out.append('const %s* %s' % (p['elem'], p['name']))
            out.append('uint32_t ' + p['count'])
        elif kind == 'mutbuf':
            out.append('%s* %s' % (p['elem'], p['name']))
            out.append('uint32_t ' + p['count'])
        elif kind == 'addr':
            out.append('%s%s* %s' % ('' if p['writes'] else 'const ',
                                     p['elem'], p['name']))
        elif kind == 'str':
            out.append('const char* ' + p['name'])
            out.append('uint32_t ' + p['count'])
        elif kind == 'pod':
            out.append('const %s* %s' % (pod_ctype(p['pod']), p['name']))
            out.append('uint32_t %sByteCount' % p['name'])
        else:
            raise ValueError(kind)
    return out
```

The generator adds one argument for a handle and two for an ordinary buffer. An input buffer has a pointer to constant elements and a count. A writable buffer drops the constant restriction. The descriptor case adds a byte count so a newer host can reject an older structure that is too short. A raw address has a separate access convention. Do not apply the copying rule for buffers to every integer that looks like an address.

## Trace the name box through both memories

The native function takes a virtual machine pointer before the four guest arguments. The host adds that pointer. The game passes a node handle, a coordinate-space choice, an output address and an element count. Four floating point numbers occupy sixteen bytes. The answer is written into memory. There is no direct return value.

`../rive-runtime/src/wasm/web/rive_module_imports.mjs:856–867`

```js
            'node_bounds': (node, world, out, outCount) => {
                const mark = stackSave();
                let out_p = 0;
                try {
                    out_p = stageIn(out, outCount * 4);
                    calls.rive_artboard_node_bounds(node, world, out_p, outCount);
                    copyOut(out_p, out, outCount * 4);
                } finally {
                    unstage(out_p, outCount * 4);
                    stackRestore(mark);
                }
            },
```

Save a mark before asking for space. A stack is temporary storage used in last-in, first-out order. Restoring its mark makes space reusable. The finally block runs even when the host throws. A nested host callback can borrow more room above this mark and return it without overwriting the outer call.

```mermaid
sequenceDiagram
    participant G as Game memory
    participant B as Browser adapter
    participant H as Host memory
    participant N as Native bounds implementation
    B->>G: Read 16 existing bytes at guest offset 128
    B->>H: Copy into temporary storage
    B->>N: Pass node, world flag, temporary address and count 4
    N->>H: Write four bounds
    B->>G: Copy 16 bytes back to offset 128
    B->>B: Release temporary storage and restore mark
```

Why copy the old answer in first? A short buffer returns early. The browser still copies back the requested span on normal return. Preserving existing values prevents an uninitialized temporary region from replacing them.

`../rive-runtime/src/wasm/wasm_scripting_vm.cpp:11386–11399`

```cpp
void artboardNodeBoundsImpl(
    WasmScriptingVM* vm,
    uint32_t handle,
    uint32_t world,
    float* out,
    uint32_t outCount)
{
  if (outCount < 4)
  {
    return;
  }
  auto host = resolveNode(vm, handle);
  // A stale node reads as a zero box, as the Luau lane's empty node does.
  AABB bounds;
```

Three values fit in twelve bytes. Starting with four values of −1, ask for only three. The first three survive the round trip and the fourth never crosses. All four remain −1. With four slots but an expired handle the function continues to the final writes with a default box. These failures have different visible consequences.

`../rive-runtime/src/wasm/wasm_scripting_vm.cpp:11421–11436`

```cpp
      TransformComponent* component = host->component;
      trackNodeRead(host, component, ScriptedReadTracker::boundsDirt());
      if (auto composer = ScriptedReadTracker::boundsComposer(component))
      {
        trackNodeRead(host, composer, ComponentDirt::Path);
      }
      bounds = scriptedNodeBounds(
          component->localBounds(),
          world != 0 ? &component->worldTransform() : nullptr);
    }
  }
  out[0] = bounds.minX;
  out[1] = bounds.minY;
  out[2] = bounds.maxX;
  out[3] = bounds.maxY;
}
```

For a live component, the read tracker registers dependencies. A later path change can invalidate bounds even if the enclosing node was not explicitly moved. World coordinates apply the component transform. Local coordinates omit it. A rectangle with local x from 2 to 6 translated right by 10 has world x from 12 to 16. Testing only the width gives four in both cases and misses the error.

## Find the first allocation that changes the cost

`../rive-runtime/src/wasm/web/rive_module_imports.mjs:45–57`

```js
    // Checked first: a range the module lacks throws before the alloc.
    // Module addresses and lengths arrive as signed i32s.
    const stageOut = (ptr, len) => {
        if (len < 0 || (ptr >>> 0) + len > moduleU8().length) {
            throw new RangeError('module range out of bounds');
        }
        const dst =
            len > kStackStageLimit ? host.malloc(len) : host.stackAlloc(len);
        if (dst === 0) {
            throw new Error(`could not stage ${len} bytes for the host`);
        }
        return dst;
    };
```

A guest address may arrive as a signed integer. The unsigned shift by zero reads its bits as a nonnegative offset. The adapter rejects negative lengths and ranges that extend past the guest memory. It checks before allocating. For this wrapper the stack limit is 4096 bytes. The condition is strictly greater than the limit. A request for 1024 floats stays on the stack. A request for 1025 needs 4100 bytes and uses the heap, which requires a matching free. These large counts are stress tests. Four numbers are enough to describe a box.

`../rive-runtime/src/wasm/web/rive_module_imports.mjs:58–76`

```js
    const stageIn = (ptr, len) => {
        const dst = stageOut(ptr, len);
        ptr >>>= 0;
        host.heapU8().set(moduleBytes.subarray(ptr, ptr + len), dst);
        if (counters.on) counters.bytesStaged += len;
        return dst;
    };
    const unstage = (dst, len) => {
        if (dst !== 0 && len > kStackStageLimit) {
            host.free(dst);
        }
    };
    const copyOut = (src, ptr, len) => {
        if (len === 0) {
            return;
        }
        moduleU8().set(host.heapU8().subarray(src, src + len), ptr >>> 0);
        if (counters.on) counters.bytesCopiedOut += len;
    };
```

The experiment counts temporary heap allocations and frees, forces a host exception, and checks that the stack mark returns to its starting point. It then requests 20,000 floats from an initial 65,536-byte memory at offset 128. The requested end is 80,128. A range error occurs before the substitute host receives the call. Repeatedly retrying this request would waste time. Increase the actual storage or correct the count first.

## Read the end of an asset without overwriting the answer

An asset is data the game can load by name. A blob is an uninterpreted sequence of bytes. For the next test the host offers just four bytes, 3, 5, 7 and 9. This is a small stand-in for Town. The real asset is much larger.

`../rive-runtime/src/wasm/wasm_scripting_vm.cpp:12408–12421`

```cpp
uint32_t readBlobBytes(
    Span<const uint8_t> bytes,
    uint32_t offset,
    uint8_t* out,
    uint32_t capacity)
{
  if (offset >= bytes.size())
  {
    return 0;
  }
  uint32_t count = (uint32_t)std::min<size_t>(capacity, bytes.size() - offset);
  memcpy(out, bytes.data() + offset, count);
  return count;
}
```

Starting at offset two leaves two bytes. A capacity of four can accept them. The smaller of capacity and remaining length is two. Start at offset four and the first branch returns zero before subtracting. A missing asset also returns zero in blobAssetReadImpl. Check the chosen name and offset before treating zero as the end of a valid stream.

`../rive-runtime/src/wasm/web/rive_module_imports.mjs:1628–1643`

```js
            'asset_read': (object, name, nameLength, offset, out, outByteCount) => {
                const mark = stackSave();
                let name_p = 0;
                let out_p = 0;
                try {
                    name_p = stageIn(name, nameLength);
                    out_p = stageOut(out, outByteCount);
                    const ret = calls.rive_blob_asset_read(object, name_p, nameLength, offset, out_p, outByteCount);
                    copyOut(out_p, out, fitted(ret, outByteCount));
                    return ret;
                } finally {
                    unstage(out_p, outByteCount);
                    unstage(name_p, nameLength);
                    stackRestore(mark);
                }
            },
```

The output uses stageOut. The old answer never travels to the host. The return value limits how much travels back. With an initial answer of four 255 values, the result becomes 7, 9, 255, 255. Reading all four bytes as fresh data would quietly append garbage. The test grows guest memory before this call and writes the result above the original limit. A cached view of the old memory would fail that test.

**Key insight.** Counting imports says little about the cost of a frame. A single box read copies 16 bytes in and 16 back. A thousand equivalent reads copy 32,000 bytes plus call overhead. A blob read can reserve a large result while returning only two bytes. Count the actual data movement and the frequency of the call before choosing a cache.

## Track a shape, its color and its destination separately

A path stores instructions such as move and line together with points. A paint chooses the appearance. The renderer places the result. A path update checks both the handle and the incoming sequence. Only a successful conversion reaches the rebuild.

`../rive-runtime/src/wasm/wasm_scripting_vm.cpp:2279–2286`

```cpp
  auto hostPath = resolvePath(vm, handle);
  if (hostPath == nullptr ||
      !guestRawPath(vm, verbs, verbCount, points, floatCount, &hostPath->raw))
  {
    return;
  }
  rebuildRenderPath(vm, hostPath);
}
```

Appending a second path takes a different route. It needs two live objects. It transforms the second path into the first and marks the drawing representation dirty. Dirty means that an earlier computed result may be stale. The ability to defer rebuilding is useful when several edits arrive before a draw. The caller still needs a path ready for rendering at the point of use.

`../rive-runtime/src/wasm/wasm_scripting_vm.cpp:2288–2308`

```cpp
void pathAddImpl(
    WasmScriptingVM* vm,
    uint32_t handle,
    uint32_t otherHandle,
    float xx,
    float xy,
    float yx,
    float yy,
    float tx,
    float ty)
{
  auto hostPath = resolvePath(vm, handle);
  auto other = resolvePath(vm, otherHandle);
  if (hostPath == nullptr || other == nullptr)
  {
    return;
  }
  Mat2D transform(xx, xy, yx, yy, tx, ty);
  hostPath->raw.addPath(other->raw, &transform);
  hostPath->renderDirty = true;
}
```

Two gradient colors need positions along the gradient. A position is called a stop. The linear shader checks those inputs before asking a factory to make a shader. A zero result can come from a missing virtual machine or invalid gradient input. A paint referring to a valid shader still needs a destination. The [renderer contract](31-renderer-contracts.md) explains why save and restore matter when applying a clip or changing opacity.

`../rive-runtime/src/wasm/wasm_scripting_vm.cpp:2707–2728`

```cpp
uint32_t shaderLinearImpl(
    WasmScriptingVM* vm,
    float sx,
    float sy,
    float ex,
    float ey,
    uint32_t colorsPtr,
    uint32_t stopsPtr,
    uint32_t count)
{
  if (vm == nullptr)
  {
    return 0;
  }
  const ColorInt* colors = nullptr;
  const float* stops = nullptr;
  if (!resolveGradientStops(vm, colorsPtr, stopsPtr, count, colors, stops))
  {
    return 0;
  }
  auto shader = vm->factory()
                    ->makeLinearGradient(sx, sy, ex, ey, colors, stops, count);
```

## Why an animation time and a sound time can disagree

An animation at frame 12 on a 60-frame timeline and a normalized position of 0.25 on a 0.8-second timeline both request 0.2 seconds. The identical number 12 in seconds mode would request twelve seconds. First resolve the animation. Then convert to seconds. Then map that global time into local playback and apply the result.

`../rive-runtime/src/wasm/wasm_scripting_vm.cpp:10367–10384`

```cpp
  auto host = resolveAnimation(vm, handle);
  if (host == nullptr)
  {
    return;
  }
  float seconds = value;
  if (mode == ArtboardWire::timeFrames)
  {
    seconds = value / (float)host->animation->fps();
  }
  else if (mode == ArtboardWire::timePercentage)
  {
    seconds = value * host->duration();
  }
  host->animation->time(
      host->animation->animation()->globalToLocalSeconds(seconds));
  host->animation->apply();
}
```

Audio has a different clock. At engine time 5 seconds, a relative request of 0.2 schedules at 5.2. An absolute request for 0.2 points into the past. This function alone does not specify what the backend will do with a past request. Without a playback engine it returns zero.

`../rive-runtime/src/wasm/wasm_scripting_vm.cpp:13827–13846`

```cpp
uint32_t audioPlaySeconds(
    WasmScriptingVM* vm,
    uint32_t sourceHandle,
    float seconds,
    bool relative)
{
  auto host = resolveAudioSource(vm, sourceHandle);
  auto engine = audioPlayEngine(vm, host);
  if (engine == nullptr)
  {
    return 0;
  }
  if (relative)
  {
    seconds += engine->timeInSeconds();
  }
  return audioPlaySound(
      vm,
      engine->playSeconds(host->source, seconds, 0, 0, audioOwner(vm), vm));
}
```

Tie a sound to an event crossing, then convert to the clock the audio device expects. A clock that slows only the goal animation does not automatically slow sound playback. See [the sound lesson](24a-sound.md) and [game state](29-match-state.md).

## Decide whether retrying can ever work

A ring is a fixed region of memory whose end wraps back to the start. Imagine a belt with 16 empty squares. You want to send twelve bytes. Four more store the length. The item fits exactly. A held reference lets a message keep a shared object alive. One such reference adds four bytes for its identifier and another four for the count. Now the same payload needs 24 bytes. Emptying this belt cannot make it fit.

`../rive-runtime/src/wasm/wasm_shared.cpp:433–461`

```cpp
uint64_t SharedRing::recordBytes(size_t size, size_t holdCount)
{
  return 4 + size + holdBytes(holdCount);
}

bool SharedRing::write(Span<const uint8_t> record, Span<const uint32_t> holds)
{
  uint32_t size = sizeWord(record.size(), holds.size());
  uint32_t count = (uint32_t)holds.size();
  Block* block = ring();
  {
    WordGuard guard(block->header.lock);
    if (block->header.closed != 0 ||
        block->used + recordBytes(record.size(), holds.size()) >
            block->header.capacity)
    {
      return false;
    }
    copyIn((const uint8_t*)&size, 4);
    copyIn(record.data(), (uint32_t)record.size());
    if (count != 0)
    {
      copyIn((const uint8_t*)holds.data(), count * 4);
      copyIn((const uint8_t*)&count, 4);
    }
  }
  m_data->notify();
  return true;
}
```

A lock prevents two writers from claiming the same squares. The writer checks the closed flag and available capacity while holding the lock. It writes the length and bytes, then any held identifiers and their count. The notification happens after that guarded region. The native wrapper retains references before writing and releases them on a failed write.

`../rive-runtime/src/wasm/wasm_scripting_vm.cpp:15199–15244`

```cpp
uint32_t sharedRingWriteImpl(
    WasmScriptingVM* vm,
    uint32_t ring,
    const uint8_t* data,
    uint32_t dataByteCount,
    const uint32_t* holds,
    uint32_t holdCount)
{
  auto found = sharedFind<SharedRing>(vm, ring);
  if (found == nullptr)
  {
    return shared_layout::kRingWriteFull;
  }
  if (WasmLane* processor = callingProcessor(vm);
      processor != nullptr && holdCount != 0)
  {
    processor->fail(kProcessorHolds);
    return shared_layout::kRingWriteFull;
  }
  uint64_t owner = sharedHolder(vm);
  auto carried = retainCarried(owner, Span<const uint32_t>(holds, holdCount));
  if (found->write(Span<const uint8_t>(data, dataByteCount), carried))
  {
    return shared_layout::kRingWriteWritten;
  }
  releaseAll(owner, carried);
  uint64_t bytes = SharedRing::recordBytes(dataByteCount, holdCount);
  uint32_t capacity = found->block()->capacity;
  if (bytes > capacity)
  {
    if (sharedWarns(vm, *found))
    {
      sharedWarn(
          vm,
          "Ring.send, Ring.writeF32 or Port.post: a %u byte record and its "
          "%llu %s never fit this %u byte ring; create it larger, or send "
          "large data as a Blob, which crosses by id",
          dataByteCount,
          (unsigned long long)(bytes - dataByteCount),
          holdCount == 0 ? "byte length" : "bytes of length and holds",
          capacity);
    }
    return shared_layout::kRingWriteNeverFits;
  }
  return shared_layout::kRingWriteFull;
}
```

```mermaid
flowchart TD
 A[Look up shared ring] --> B{Ring exists?}
 B -->|No| C[Return 0]
 B -->|Yes| D{Processor carrying references?}
 D -->|Yes| E[Fail processor and return 0]
 D -->|No| F[Retain references and attempt write]
 F -->|Success| G[Return 1]
 F -->|Failure| H[Release retained references]
 H --> I{Record larger than total capacity?}
 I -->|Yes| J[Return 2]
 I -->|No| C
```

The numeric results come from shared_layout.py lines 122–127. A result of one means written. Two means this record can never fit that capacity. Zero also covers a missing ring or a refusal. Check lifetime and context before waiting for space. In particular, this diagram describes the native wrapper. A browser worker can use the separate shared-memory implementation. A game import cannot establish which route ran.

## Which lessons belong to each imported group?

The [stored values lesson](34-stored-values.md) uses the same reference to distinguish saved fields from their initializers. The reference lists every individual signature. Start with a problem and choose the group whose data could explain it. The short names below omit the common rive prefix and v1 suffix.

| Groups | First check | Failure that can fool a reader |
|---|---|---|
| rt, blob | Inspect a launch argument and the available asset bytes | rtArgImpl can return the largest unsigned 32-bit value for a missing argument. A blob read can return zero. |
| data, artboard | Compare the live data instance and the current node | A string read too small to fit can leave the remembered sent value unchanged. A stale node can return a zero box. |
| font, text | Compare typeface metrics, selected runs and layout descriptor size | A missing or undersized layout descriptor causes an early return. A glyph number alone does not describe a character's placement. |
| path, paint, shader, renderer | Follow points through paint setup into the drawing state | A valid path can still be hidden by a clip or opacity. |
| image, gpu | Check storage, dimensions and pipeline compatibility | The factory can reject a pixel buffer. Follow the [38 graphics imports](30-gpu-bridge.md) for device failure paths. |
| audio | Compare relative and absolute engine clocks | The no-audio build returns zero for a playback request. |
| lanes, shared | Check the execution context, message capacity and ownership | A failed write does not always mean wait longer. |
| canvas, buffer, mesh_instances, measure, file | Inspect the imported release calls | A cleanup function alone cannot establish creation or use. The file group also releases bindable objects. |
| net | The observed import is body_cancel | Cancellation support alone does not demonstrate a network match. |

Return to the [runtime reference](../media/atlas/index.html) and search string_get. Find the assignment to hasSent. Predict its value after requesting a string larger than the supplied capacity. The correct answer depends on the previous value. The branch skips the assignment. It does not clear the old flag. This is the difference between a function that leaves state unchanged and one that resets it.
