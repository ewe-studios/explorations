# How a browser starts the Rive runtime and the game

A browser must start two programs before a scripted match can respond. The first program reads a Rive file and draws artboards. The second program comes from the game file. It supplies the behavior of the scripted layout. A page can finish the first step and still have no playable match.

This chapter traces the browser sources. The local offline player uses the native path in [the runtime chapter](02-runtime.md). We did not run the export on a website. The trace describes what these checkouts implement. It cannot identify which build a remote site deployed.

Paths that start with `rive-wasm` refer to sibling revision `9703d57c3c1dc1d7c954a947f52c1164b5239937`. Paths that start with `rive-runtime` refer to sibling revision `c05023f6572ebc91c827ecb0738a9b6604185644`.

## Read the startup sequence

Imagine choosing a game on a tablet. You see a pitch first. The ball still needs rules for what happens when you tap it. Ask three questions in order. Can the browser run the player? Can it read the pitch and the players? Can it start the rules? A yes to the first two can still leave a silent picture.

A byte is one small unit of stored data. A file is a sequence of those units. A module contains instructions. Compiling checks those instructions and prepares code the computer can run. Starting one copy gives it somewhere to keep changing values such as the score. In the excerpts, `await` pauses the current operation until a result arrives. Other work can continue.

## Know which program owns a failure

WebAssembly is a binary format for executable code. A browser can compile these bytes into a reusable module. An instance pairs the module with memory and functions supplied by its host. For Rive, those functions include requests to read assets and issue drawing commands.

The browser version of the C++ runtime is itself a WebAssembly program. Emscripten builds this program and provides JavaScript functions that call C++. The separate game module comes from the `scripts_as` record in `build/inventory.txt:129–131`. Its content envelope has 769,706 bytes. The following `Game` record associates the program with the game script.

| Component | Job | Source |
|---|---|---|
| TypeScript player | Start the runtime, import the file, select an artboard and schedule work | `rive-wasm/js/src/rive.ts:2280,2793,3963` |
| Runtime loader | Share the main runtime across callers | `rive-wasm/js/src/runtimeLoader.ts:516–541` |
| Browser graphics bridge | Acquire a device and connect a canvas | `rive-wasm/wasm/js/webgpu_renderer.js:99–172,260–294` |
| File bridge | Copy input bytes to C++ memory and import them | `rive-wasm/wasm/src/bindings.cpp:466–495` |
| Script runner | Prepare and start each registered game module | `rive-runtime/src/wasm/web/rive_script_runner.mjs:2384–2405,4252–4279` |

```mermaid
flowchart TD
    A["Caller requests runtime"] --> B{"Runtime already available?"}
    B -->|Yes| C["Use shared runtime"]
    B -->|No| D["First request starts loading and pending callers queue"]
    D --> E{"WebGPU package?"}
    E -->|Yes| F{"Adapter found?"}
    F -->|No| G["Notify error callbacks"]
    E -->|No| H["Select runtime build"]
    F -->|Yes| H
    H --> I["Initialize selected runtime"]
    I -->|Success| C
    I -->|All load attempts fail| G
    C --> J["Import game bytes"]
    J --> T{"File and script startup available?"}
    T -->|Yes| K["Prepare registered script modules"]
    K --> L["Call startScripts on file"]
    T -->|No| U["Return import result without startup"]
    U --> V{"Valid file?"}
    L --> V
    V -->|Yes| W["Player can select an artboard"]
    V -->|No| X["Cannot select an artboard"]
```

## Share one runtime across requests

A pending request can serve several callers. In `rive-wasm/js/src/runtimeLoader.ts:516–530`, the first caller sets a flag before starting work. The later caller sees the flag and skips the start operation.

`../rive-wasm/js/src/runtimeLoader.ts:518–521`

```ts
if (!RuntimeLoader.isLoading) {
  RuntimeLoader.isLoading = true;
  RuntimeLoader.loadRuntime();
}
```

A callback is a function the loader calls when the result is ready. The loader queues success callbacks and optional error callbacks while no runtime exists. After initialization, it calls the new success callback with the existing runtime. The promise form uses this same path at lines 538–541.

`../rive-wasm/js/src/runtimeLoader.ts:538–542`

```ts
public static awaitInstance(): Promise<rc.RiveCanvas> {
  return new Promise<rc.RiveCanvas>((resolve, reject) =>
    RuntimeLoader.getInstance(resolve, reject),
  );
}
```

For example, two calls before initialization can share one runtime download. They can still import two game files. Each file can then supply a separate artboard instance and game state.

The loader distinguishes the availability of graphics hardware from the availability of worker threads. WebGPU gives a web page access to the graphics processing unit. The WebGPU package uses a browser graphics interface that exposes an adapter. An adapter describes an available graphics implementation. A device represents an active connection to one implementation.

At `rive-wasm/js/src/runtimeLoader.ts:344–376` the loader first asks whether an adapter exists. A missing interface returns false. A rejected request also returns false.

`../rive-wasm/js/src/runtimeLoader.ts:372–375`

```ts
return gpu.requestAdapter().then(
  (adapter) => !!adapter,
  () => false,
);
```

For a WebGPU build, failure here calls `notifyError`. It stops before the runtime download. The separate thread decision at lines 416–433 can refuse a threaded build if that build is absent or disabled. A caller-supplied runtime binary also selects an unthreaded path. If the threaded build fails to load, lines 405–413 log the error and call `loadUnthreaded`. Changing the thread count cannot supply a missing adapter.

Failure of an unthreaded download has a second recovery path. In `rive-wasm/js/src/runtimeLoader.ts:466–505` the loader compares the attempted address with the configured fallback. A different fallback clears the supplied binary and retries there. Failure at the fallback ends the attempt. At lines 266–276 the loader resets its loading flag, calls queued error handlers and clears the success queue. A later request can try again.

## Connect an actual device and canvas

The renderer requests a device during startup. A successful adapter check alone is insufficient. At `rive-wasm/wasm/js/webgpu_renderer.js:155–172`, the adapter request asks for high performance and uses the page's immersive-display setting. The following branch handles a missing adapter.

`../rive-wasm/wasm/js/webgpu_renderer.js:162–164`

```js
if (!adapter) {
  throw new Error("Rive: no WebGPU adapter is available");
}
```

An advertised feature can still fail a real shader compilation. Lines 101–116 probe clipping support. The renderer discards the first device if the probe fails. It repeats the request without the failing feature.

`../rive-wasm/wasm/js/webgpu_renderer.js:108–114`

```js
if (
  device["features"]["has"]("clip-distances") &&
  !(await clipDistancesCompile(device))
) {
  device["destroy"]();
  device = await requestDeviceWithout(gpu, "clip-distances");
}
```

On a page, lines 224–243 start the request early. They also add the startup dependency `webgpu-device`. This dependency prevents the main runtime from reporting success while the device request is pending. A request failure aborts startup.

The JavaScript renderer constructor needs a way to give a canvas object to the compiled code. A document query cannot reach every canvas. A canvas might have no parent in the document. At lines 281–290 the bridge registers the object under a temporary key.

`../rive-wasm/wasm/js/webgpu_renderer.js:286–291`

```js
specialHTMLTargets[key] = canvas;
try {
  renderer = makeWebGPURenderer(key, canvas.width, canvas.height, bgra);
} finally {
  delete specialHTMLTargets[key];
}
```

**Key insight.** The key lasts only for the lookup. The surface retains the canvas context. Removing the key is safe even when creation succeeds. The `finally` block also removes the key after an exception.

In `rive-wasm/wasm/src/bindings_webgpu.cpp:2401–2408`, the bridge takes ownership of a device handle and increments a generation number. At lines 2426–2449, `makeWebGPURenderer` checks the device, creates a surface, and requests a render context. A missing device, surface or context returns a null pointer. The surface is the destination for images that the page can display.

`../rive-wasm/wasm/src/bindings_webgpu.cpp:2432–2437`

```cpp
wgpu::Device device = t_device;
wgpu::Surface surface = makeCanvasSurface(selector.c_str());
if (surface == nullptr)
{
    return nullptr;
}
```

If the device disappears, `rive-wasm/wasm/js/webgpu_renderer.js:210–222` reports the loss and clears the matching device. It starts a replacement request. Lines 260–268 throw if a caller creates a renderer too early. The error asks the caller to await `initWebGPU()`.

## Import the game bytes

The player passes the game buffer to the selected runtime. At `rive-wasm/js/src/rive.ts:2443–2459`, the arguments carry the asset loader, network asset setting, rendering session, deferred decoding choice and cloud endpoint.

`../rive-wasm/js/src/rive.ts:2446–2453`

```ts
this.file = await this.runtime.load(
  new Uint8Array(this.buffer),
  loader,
  this.enableRiveAssetCDN,
  this.session,
  this.deferDecoding,
  RuntimeLoader.addFileCloud(this.runtime, this.cloud ?? null),
);
```

A rendering session connects a file to the resources used for drawing. If the call throws, the catch block releases the session and propagates the failure. Successful loading follows the ownership rules in [resource lifetime](10-resources.md).

The wrapper at `rive-wasm/wasm/js/webgpu_renderer.js:327–350` creates the loader chain. The lower-level function at `rive-wasm/wasm/src/bindings.cpp:466–495` allocates a vector and uses a typed memory view to fill it.

`../rive-wasm/wasm/src/bindings.cpp:474–478`

```cpp
const auto l = byteArray["byteLength"].as<unsigned>();
rv.resize(l);

emscripten::val memoryView{emscripten::typed_memory_view(l, rv.data())};
memoryView.call<void>("set", byteArray);
```

With the supplied export, the vector size here is 10,031,746 bytes. The JavaScript array and C++ vector have distinct storage. The function passes the vector to `rive::File::import`. It hands the resulting file to the JavaScript binding with `file.release()`. This transfers ownership of the retained reference. It does not destroy the newly imported file.

## Wait for the game program

The browser script runner separates registration from execution. At `rive-runtime/src/wasm/browser_scripting_vm.cpp:439–473`, `BrowserScriptingVM::make` needs the page runner. Failure to attach logs a message and returns a null pointer. When the runner is present, registration receives the machine handle, module address, byte length and permitted external calls.

`../rive-runtime/src/wasm/browser_scripting_vm.cpp:464–468`

```cpp
riveWebRegister(
      handleOf(vm.get()),
      module.data(),
      (uint32_t)module.size(),
      ffiGrants);
```

The JavaScript load wrapper calls `startFileScripts` after import. At `rive-wasm/wasm/js/shared.js:41–50`, the following condition permits builds that lack a script backend to return the file. That result alone gives no proof of gameplay.

`../rive-wasm/wasm/js/shared.js:43–49`

```js
if (!file || !scripting || !file["startScripts"]) {
  return Promise.resolve(file);
}
return scripting["prepare"]().then(function () {
  file["startScripts"]();
  return file;
});
```

```mermaid
sequenceDiagram
    participant J as JavaScript loader
    participant F as Compiled File
    participant R as Browser script runner
    participant B as Browser engine
    J->>F: Import file
    F->>R: Register module bytes
    F-->>J: File handle
    J->>R: prepare
    R->>B: Compile module
    B-->>R: Compiled module
    R->>R: Check owner and prepare parallel work
    R->>B: Instantiate with host imports
    B-->>R: Instance
    R->>R: Await lanes and check owner before adoption
    R-->>J: Preparation settled
    J->>F: startScripts
    F->>R: Start registered machine
    F->>F: Register valid scripts
```

In `rive-runtime/src/wasm/web/rive_script_runner.mjs:4252–4262`, the runner visits machines without an instance or error. It stores a pending promise per machine. The diagram follows a successful preparation. A lane is a separate unit of work for the module. Lines 2384–2412 check the owner after compilation and again after instantiation and the lane wait. A released owner has handle zero. The catch block saves an error on the entry. Consequently the preparation promise can finish even though a particular module failed. The runner also waits for pending external function preloads. The two owner checks prevent a late result from attaching to a released machine.

`../rive-runtime/src/wasm/web/rive_script_runner.mjs:2395–2399`

```js
const instance = await WebAssembly.instantiate(
    module,
    importsFor(entry, module)
);
await lanes;
```

At `rive-runtime/src/wasm/browser_scripting_vm.cpp:489–507`, `start` claims the prepared instance and boots the module. At `rive-runtime/src/file.cpp:1859–1916`, the file handles three results.

| Result | What happens to the script |
|---|---|
| `started` | The file can register scripts on the valid machine |
| `preparing` | The file keeps the waiting registrations for a later call |
| `failed` | The file reports an error, clears affected generator references and removes that machine |

Script admission is a separate decision. `rive-runtime/src/file.cpp:1920–1937` checks verification and build settings. A local tool preview can accept content that a deployed runtime rejects. A local compile cannot establish that an unsigned wrapper will play in a browser.

Finally, `rive-wasm/js/src/rive.ts:3963–3984` selects the named artboard or the file default. A failed lookup throws `Invalid artboard name or no default artboard`. A valid lookup sets volume and display scale, wakes the loop and creates an animator. For this game the relevant name is `Bicycle Kicks`. Follow [one frame](07-frame.md) to see what changes after that selection.
