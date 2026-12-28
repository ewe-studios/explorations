# How the native runtime plays a game inside an artboard

The offline player gives the supplied game a clock, input events and a renderer. The game supplies its own state machine and drawing code. This division lets us follow a frame from a file on disk to a Metal texture. We can inspect these interfaces even when the preview cannot start.

Read [the file map](01-architecture.md) first. Then follow [the shaders](03-shaders.md) and [the scenes](04-scenes.md). Runtime paths below start at `../rive-runtime`, revision `c05023f6572ebc91c827ecb0738a9b6604185644`. The runtime is written in C++. The installed Rive executable may use a different revision. This is a source trace of the local execution path. We have no capture of the running game.

## Two files have separate jobs

The outer file owns the window-sized surface. The inner file owns the game. An artboard is a named collection of drawing objects. A state machine selects active animation states and handles events. A view model stores named data for the objects that use it.

In `offline/scene.rml:2–8`, the outer scene declares one binary asset and one script. The file name selects the bytes at build time. The asset name selects them at run time.

```xml
<BlobAsset file="game.bin" exportFlags="1" name="game" id="0:40"/>
<ScriptAsset file="Player.as" name="Player" id="0:41"/>
```

The export flag keeps the asset when the script finds it by name. The symbolic link `offline/game.bin` points to the original export. Moving the offline directory alone breaks that link. Run `rive offline --test` from the project root to check the input size. A successful test confirms that the test runner read the asset. It cannot confirm that a graphics device exists.

The outer script uses AnimaScript. The compiler produces WebAssembly, a binary instruction format. Rive runs that code in a virtual machine. The game has its own module, `scripts_as`, and a script record named `Game`. At `src/file.cpp:1958–1978`, the runtime distinguishes module startup from script registration. This explains why the small script record can refer to a large program.

```mermaid
flowchart TD
    A["Offline artboard, 1280 by 720"] --> B["Player.init calls load"]
    B --> C{"Blob named game exists?"}
    C -->|No| D["Log Missing local game"]
    C -->|Yes| E["Wait for decodeFile"]
    E -->|Success| F["Request Bicycle Kicks artboard"]
    E -->|Failure| G["No game assigned"]
    F --> H["Release file wrapper"]
    H --> I{"Artboard returned?"}
    I -->|Yes| J["Set size and retain game"]
    I -->|No| G
```

## Load the file and keep the right object alive

The player starts work before the inner game exists. In `offline/Player.as:9–56`, `game: Artboard?` starts as `null`. The question mark permits that empty state. The host calls the following method once for a new player.

```as
    override init(context: Context): bool {
        this.board = context.artboard();
        this.screen.moveTo(Vector.xy(0,0));
        this.screen.lineTo(Vector.xy(1280,0));
        this.screen.lineTo(Vector.xy(1280,720));
        this.screen.lineTo(Vector.xy(0,720));
        this.screen.close();
        this.load(context);
        return true;
    }
```

The Boolean result accepts the initialization of the outer node. The asynchronous method `load(context: Context): Promise<void>` takes a context for this file. Its promise signals completion without a return value. A missing asset logs a message and ends the method. For an available asset, the load pauses at this line in `offline/Player.as:47`.

```as
let file = await context.decodeFile(data);
```

The native boundary is in `src/wasm/wasm_scripting_vm.cpp:12820–12890`. The local decoder accepts a byte range and space for a status code. A handle is an integer that selects an object in a table. This function returns a file handle on success. Zero indicates failure.

```cpp
uint32_t fileDecodeImpl(
    WasmScriptingVM* vm,
    const uint8_t* bytes,
    uint32_t byteCount,
    uint32_t* statusOut,
    uint32_t statusCount)
```

The decoder writes the first status only if `statusCount` is positive. The build condition `WITH_RIVE_SCRIPTNET` also controls local decoding in this source. A build can lack this feature even if all bytes are on disk.

| Status from `FileDecodeWire` | Cause in this path | Check |
|---|---|---|
| `statusUnavailable` | The build omits this decoder | Check the host build features |
| `statusNoFactory` | The virtual machine or its factory is absent | Check host initialization |
| `statusUnsupportedVersion` | The importer rejects the version | Compare the runtime and file versions |
| `statusMalformed` | Empty input or another failed import | Check the input length and original file |
| `statusOk` | The importer returned a file | Check the artboard name next |

The factory creates runtime resources. In `src/scripted/decoded_file.cpp:22–36`, `importDecodedFile` passes the host factory and script policy to the file importer. The two null arguments leave these optional dependencies unset.

```cpp
auto file = File::import(
      bytes,
      factory,
      result,
      nullptr,
      nullptr,
      requireSignedScripts);
```

When decoding succeeds, the wrapper logs the available names. It requests the game by name in `offline/Player.as:48–54`.

```as
let game = file.artboard("Bicycle Kicks");
file.release();
```

**Key insight.** Releasing this file wrapper leaves the selected artboard alive. At `src/wasm/wasm_scripting_vm.cpp:13340–13350`, the native object receives a reference to the file and takes ownership of the decoded root. The player releases that artboard separately in `dispose(): void` at `offline/Player.as:118–121`.

```cpp
return vm->handles().mint(
      WasmScriptingVM::HandleTable::Tag::artboard,
      new HostArtboard(host->file, std::move(root)));
```

The local helper `bindRoot` creates an embedded artboard. It discards an incoming view model if that model belongs to another file. Otherwise, it can reuse the supplied instance. The normal named lookup creates a default instance. In `src/scripted/decoded_file.cpp:92–121`, the state machine receives its data before binding.

```cpp
root.stateMachine = artboard->defaultStateMachine();
if (root.stateMachine != nullptr)
{
  if (root.viewModel != nullptr)
  {
    root.stateMachine->setViewModelInstance(root.viewModel);
  }
  root.stateMachine->bind();
}
```

## Route one press and one frame

The outer node forwards a press only after the artboard exists. Its focus target appears in `offline/scene.rml:13–16`. The child has its own focus targets for gameplay and nickname entry. For example, a physical S key and a typed letter S can go to different handlers.

```as
override keyboardEvent(e: KeyboardEvent): bool {
    let g = this.game;
    return g != null && g.keyboardEvent(e);
}
```

In `src/wasm/wasm_scripting_vm.cpp:10593–10626`, `artboardKeyboardEventImpl` resolves the child handle. A missing host or state machine returns zero. Otherwise, `hostedKeyInput` receives the key code, modifier bits, pressed flag and repeat flag. Its Boolean result tells the parent whether the child handled that event. This path does not establish which game action the inner code chose.

| Outer method in `offline/Player.as:57–122` | Argument and result | Effect |
|---|---|---|
| `advance(seconds: f64): bool` | Elapsed seconds, always true | Advance a ready child and request more ticks |
| `draw(r: Renderer): void` | Active renderer | Fit the entire game in the outer artboard and center it |
| `keyboardEvent(e: KeyboardEvent): bool` | Physical key | Return the child result, or false |
| `textEvent(e: TextInput): bool` | Entered text | Return the child result, or false |
| `pointerDown`, `pointerMove`, `pointerUp` | Each takes `e: PointerEvent` and returns `void` | Mark a nonzero child result with `e.hit()` |
| `pointerExit(e: PointerEvent): void` | Pointer leaves | Forward exit without claiming it |
| `pointerScroll(e: ScrollEvent): void` | Scroll movement | Mark a nonzero child result |
| `gamepadConnected`, `gamepadDisconnected` | Each takes `e: GamepadEvent` and returns `void` | Forward device changes |
| `gamepadEvent(e: GamepadEvent): bool` | Controller input | Return true for a nonzero child result |
| `dispose(): void` | No argument | Release the child if present |

The player updates the scale during draw. It uses the smaller of the available width divided by 1280 and height divided by 720. A press starts inside the fitted image only. Move and release can continue outside it. For a scale of one half and a top margin of 20, window row 70 becomes game row 100. Subtract the margin, then divide by one half. A movement of 10 becomes 20 because a change has no origin to subtract. The same distinction applies to scroll position and scroll distance. For zero scale the wrapper skips mapping. An event before the first fit uses the initial scale of one.

For a frame of 16 milliseconds, the caller passes 0.016 seconds. The local branch at `src/wasm/wasm_scripting_vm.cpp:9604–9610` applies the caller's display settings. It then calls the host artboard.

```cpp
showWithCaller(vm, *host->artboard);
return host->advance(seconds) ? 1 : 0;
```

A separate call draws the result. At `src/wasm/wasm_scripting_vm.cpp:9666–9683`, both the renderer and the artboard must resolve. At `src/scripted/scripted_drawable.cpp:28–51`, the runtime checks that the object draws and has a valid virtual machine. It applies the world transform before calling the script.

```cpp
renderer->transform(worldTransform());
m_vm->callDraw(this, m_self, renderer);
```

```mermaid
sequenceDiagram
    participant App as Native player
    participant P as Outer Player
    participant G as Game artboard
    participant S as Scripted drawable
    Note over P,G: Ready child and positive display scale
    App->>P: keyboardEvent
    P->>G: Forward event if ready
    G-->>P: Handled flag
    P-->>App: Handled flag
    App->>P: advance 0.016 seconds
    P->>G: advance 0.016 seconds
    P-->>App: true
    App->>P: draw with renderer
    P->>G: draw
    G->>S: Draw visible script
    S->>S: Apply transform and callDraw
```

## Convert graphics commands into a composited image

A canvas makes three-dimensional graphics available as an image in an ordinary Rive scene. The game module contains names such as `canvas_new`, `canvas_image`, `pass_begin` and `pass_draw_indexed`. These names identify interfaces. They do not give the order of operations in a particular frame.

The graphics processing unit receives work through native objects. At `src/wasm/wasm_scripting_vm.cpp:3698–3730`, `gpuCanvasNewImpl` accepts the virtual machine and two unsigned dimensions. A zero dimension creates a handle without backing storage. This permits layout to resolve the size later. A positive size needs a graphics context, a canvas and a texture view. Failure at any of those three steps returns zero.

On Metal, `renderer/src/metal/render_context_metal_impl.mm:1186–1214` allocates a texture for both writing and reading. Four eight-bit channels store red, green, blue and opacity. The backing has one level. A 1280 × 720 texture of this format contains 3,686,400 bytes of pixel data before alignment. Intermediate images and depth buffers cost extra.

```cpp
desc.usage = MTLTextureUsageRenderTarget | MTLTextureUsageShaderRead;
```

A pipeline specifies the shader entry points and vertex layout. A pass groups drawing commands that write to selected targets. At `src/wasm/wasm_scripting_vm.cpp:6369–6395`, `gpuPipelineNewImpl` checks descriptor sizes and layout counts. At lines 4053–4078, `gpuPassBeginImpl` checks the attachment records and optional label length.

An index buffer selects vertices by number. At lines 4759–4825, the runtime checks the active pass and the requested ranges. A backend that must limit indices can issue a checked indirect draw. The direct branch uses these arguments.

```cpp
host->pass->drawIndexed(
      indexCount,
      instanceCount,
      firstIndex,
      baseVertex,
      firstInstance);
```

For example, six indices and one instance can draw a rectangle as two triangles. The first index selects the start in the index buffer. The base vertex offsets vertex numbers. The first instance offsets the instance number. This example explains the interface. It gives no measured game draw count.

At lines 4997–5020, `gpuPassFinishImpl` finishes an open pass and clears its drawing bindings. At lines 3770–3788, `gpuCanvasImageImpl` returns a handle that retains the canvas and its render image. A missing backing image returns zero. This explains how the native renderer can use the result without reading pixels into the game script.

Continue to [shader inputs and effects](03-shaders.md). Compare [visible scene changes](04-scenes.md) with the source before assigning any pass to a specific frame.

## Diagnose a blank screen in order

A blank window can mean that no game exists yet or that a valid game drew no visible pixels. Start with the wrapper's log. Missing local game means the blob lookup failed before decoding. A list of artboard names means decoding reached the next statement. Check the spelling of Bicycle Kicks within that list. An absent name leaves the game field empty even while the outer node keeps advancing.

If the name exists, inspect the dimensions passed to fit. With width zero the draw guard exits. Restore positive dimensions before asking about shaders. Finally, compare one draw with two advances separated by a visible time interval. A static menu with working input can indicate a clock problem. A moving menu with misplaced taps points toward the inverse transform. This order isolates the earliest boundary that failed. A successful file length test alone stops at the first boundary.
