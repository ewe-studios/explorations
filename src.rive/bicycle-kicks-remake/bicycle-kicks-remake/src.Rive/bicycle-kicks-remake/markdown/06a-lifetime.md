# Give two players one file and close them safely

Suppose a page shows a match and a small preview of the same game. The browser can share the program that reads files. Each view still needs its own animation clock. Some rendering paths even require a second import of the same bytes. To predict when that happens, identify the owner of each object.

Read [the startup trace](06-web-host.md) for the graphics device and [the frame loop](07-frame.md) for timing. All paths here start at `../rive-wasm/js`. The exercises use Node 26.15.1 in that directory. They execute selected TypeScript methods from revision `9703d57` with controlled substitutes for the network and graphics device. No package installation or game preview is involved. Verify the lines before running them on another revision.

## Count the people still using the file

Imagine a big scoreboard and a small preview. Closing the preview must leave the scoreboard working. A reference is a recorded claim on a resource. For an ordinary shared import, suppose two active players hold one claim each. Closing the preview changes the count from two to one. Closing the scoreboard changes one to zero. Only then can the runtime discard the shared resources.

In `src/rive.ts:2589–2604`, the test `referenceCount <= 0` means zero or fewer references remain. The code removes listeners, releases the file and bindable artboards, then releases the session. The order matters because those artboards use the session's resources. The caller's JavaScript variable carries no extra counted claim. See lines 4690–4705. Do not call file cleanup early to simulate a viewer closing.

## Choose who runs the loop

At the high level, `new Rive(...)` accepts `RiveParameters` and starts loading. You give it a canvas, a file source and playback choices. See `src/rive.ts` lines 1736–1937 and 3070–3189. This path handles browser listeners, frame scheduling and cleanup. It fits a page that displays one autonomous interactive artboard.

The advanced package's default export also has the name Rive. In `src/rive_advanced.mjs.d.ts` line 33 it is a function returning a promise for a module.

`../rive-wasm/js/src/rive_advanced.mjs.d.ts:33–33`

```ts
declare function Rive(options?: RiveOptions): Promise<RiveCanvas>;
```

A promise represents an eventual result or failure. Awaiting this one gives access to constructors and services. The name `RiveCanvas` can mislead a beginner. It represents the runtime application programming interface. The actual drawing surface enters later at lines 204–208.

`../rive-wasm/js/src/rive_advanced.mjs.d.ts:204–208`

```ts
makeRenderer(
  canvas: HTMLCanvasElement | OffscreenCanvas,
  useOffscreenRenderer?: boolean,
  options?: RendererOptions,
): WrappedRenderer;
```

The distinction matters if a game engine already has a clock. Advanced callers can decide exactly when to advance and draw. They also inherit work the high-level player does for them. The return type `WrappedRenderer` covers a Renderer and a CanvasRendererProxy at lines 604–610. Check the actual build before assuming a backend-specific feature exists.

```mermaid
flowchart TD
    A[Page needs a scene] --> B{Who owns time?}
    B -->|Player| C[Rive parameters and callbacks]
    B -->|Engine| D[Await advanced runtime]
    D --> E[Create renderer and import File]
    E --> F[Create Artboard and StateMachineInstance]
    F --> G[Advance and draw on engine clock]
    C --> H[Player schedules its own frames]
    G --> I[Engine releases each owned object]
    H --> J[Player cleanup]
```

## Exercise one. Start twice and fail once

Predict how many loads two simultaneous callers start. Then predict how many promises reject when the shared operation fails. In `src/runtimeLoader.ts` lines 516–542 one flag controls startup, while separate queues collect completion callbacks.

`../rive-wasm/js/src/runtimeLoader.ts:518–521`

```ts
if (!RuntimeLoader.isLoading) {
  RuntimeLoader.isLoading = true;
  RuntimeLoader.loadRuntime();
}
```

This experiment keeps the real queue logic. Its replacement for `loadRuntime` counts starts. The loop at the end deliberately delivers an error to every waiting caller. The built-in TypeScript utility removes type annotations before Node evaluates the two methods. Use only the trusted local checkout for these exercises.

```sh
node --input-type=module <<'JS'
import {readFileSync} from "node:fs";
import {stripTypeScriptTypes} from "node:module";
import assert from "node:assert/strict";
const lines = readFileSync("src/runtimeLoader.ts","utf8").split("\n");
const code = "class RuntimeLoader {\n" + lines.slice(515,542).join("\n") + "\n}";
const R = Function(stripTypeScriptTypes(code)+"\nreturn RuntimeLoader")();
let starts = 0;
Object.assign(R,{callBackQueue:[],errorCallbackQueue:[],loadRuntime(){starts++}});
const a = R.awaitInstance(), b = R.awaitInstance();
assert.equal(starts,1);
assert.equal(R.callBackQueue.length,2);
for (const cb of R.errorCallbackQueue) cb(new Error("offline"));
console.log(starts,(await Promise.allSettled([a,b])).map(r=>r.status));
JS
```

The output is `1 [ 'rejected', 'rejected' ]`. A single download can leave two players waiting for recovery. For the success case, replace the error loop with `for (const cb of R.callBackQueue) cb({ready:true})`. Both results should say fulfilled. This test isolates registration. It cannot verify the transport, retry policy or a browser's WebAssembly support.

Module readiness still leaves the file to load. The advanced signature at `src/rive_advanced.mjs.d.ts` lines 184–191 separates the byte array, asset policy and rendering session.

`../rive-wasm/js/src/rive_advanced.mjs.d.ts:184–191`

```ts
load(
  buffer: Uint8Array,
  assetLoader?: FileAssetLoader,
  enableRiveAssetCDN?: boolean,
  session?: DeferredSession | null,
  deferDecoding?: boolean,
  cloudEndpoint?: number,
): Promise<File>;
```

Deferred decoding postpones some parsing until first use. Deferred rendering records drawing work for replay. These options affect different stages. Choosing lazy decoding may move work into the first scene change. Recording changes how the renderer consumes resources.

## Separate a ready scene from a visible one

The high-level player fires Load before advancing paused machines. This lets a callback initialize a nickname before that paused-machine advance. In `src/rive.ts` lines 3760–3787, errors thrown synchronously inside that callback go to the console. An error loading the configured scene reaches LoadError. These paths deserve separate tests.

`../rive-wasm/js/src/rive.ts:3777–3780`

```ts
this.readyForPlaying = true;
this.taskQueue.process();

this.drawFrame();
```

Readiness comes first because a command submitted too early joins the queue. Reversing these lines could make a queued task requeue itself indefinitely.

A loaded scene can occupy a zero-sized rectangle. At lines 5083–5101 the high-level resizing method uses the Cascading Style Sheets (CSS) rectangle and a pixel ratio.

`../rive-wasm/js/src/rive.ts:5085–5088`

```ts
const { width, height } = this.canvas.getBoundingClientRect();
const dpr = customDevicePixelRatio || window.devicePixelRatio || 1;
this.canvas.width = dpr * width;
this.canvas.height = dpr * height;
```

At 640 by 360 CSS pixels and a ratio of two, the backing surface holds 1280 by 720 pixels. A hidden container measuring zero produces zero even at high density. Resize after showing it. With `Fit.Layout` the method separately divides CSS dimensions by the layout scale factor when assigning artboard size. That keeps a denser display from doubling every layout distance.

## Why sharing can cause another import

A deferred session records work against resources owned by a renderer. Replaying the same resource identifiers in a different context could reference absent textures. The high-level resolver in `src/rive.ts` lines 3798–3892 makes the file's import mode part of its decision.

`../rive-wasm/js/src/rive.ts:3854–3857`

```ts
if (!file.sessionClaimed && attachSession.call(renderer, session)) {
  file.claimSession();
  return;
}
```

On a page renderer an ordinary immediate import stays immediate even if the player requests deferred drawing. A deferred file takes priority over a player request for immediate drawing when attachment succeeds. The first successful attachment claims the session. The comment at lines 3852–3853 rules out offering that original session again after its renderer disappears. Its resources died with the renderer.

| Situation | Action in this revision | Consequence |
|---|---|---|
| Ordinary file on a replay worker | Attempt to attach a deferred copy | A second import may occur before the first picture |
| Deferred file on a renderer lacking `attachSession` | Reimport in immediate mode | A shared offscreen renderer can take this route |
| Existing session already claimed | Try another deferred import | The second viewer can own a private copy |
| Attachment still fails on a worker | Warn and return | The worker has no immediate drawing route |
| Attachment still fails on a capable page renderer | Detach and reimport in immediate mode | The requested setting can differ from the result |

Ask the player what actually happened. Lines 4729–4731 consult the active renderer.

`../rive-wasm/js/src/rive.ts:4729–4731`

```ts
public get deferredRendererActive(): boolean {
  return this.renderer?.deferredActive?.() ?? false;
}
```

This value cannot guarantee that the game's custom graphics processing unit (GPU) drawing reached the screen. Check the canvas and scene content too. Under the advanced programming interface, `RendererOptions` at lines 347–376 also provides build-specific callbacks for context restoration and canvas size limits.

## Exercise two. Close a player during fallback

The following probe extracts the real resolution and release methods. Predict the order of the log. The first player borrows a caller-supplied file. We simulate a reload and then a final teardown. The second player has no attachment method. Its replacement import completes after teardown has begun.

```sh
node --input-type=module <<'JS'
import { readFileSync } from "node:fs";
import { stripTypeScriptTypes } from "node:module";
import assert from "node:assert/strict";
const src = readFileSync("src/rive.ts", "utf8").split("\n");
const lines = (a,b) => src.slice(a-1,b).join("\n");
const code = "class Probe {\n"+lines(3798,3892)+"\n"+lines(4696,4705)+"\n}";
const Probe = Function(stripTypeScriptTypes(code)+"\nreturn Probe")();
const log = [];
const file = {
  deferredSession: {}, sessionClaimed:false,
  claimSession(){ this.sessionClaimed=true; log.push("claim") },
  cleanup(){ log.push("release") },
  async reimport(mode){
    log.push("reimport "+mode);
    return {destroyIfUnused(){ log.push("discard") }};
  }
};
const p = Object.assign(new Probe(), {
  renderer:{attachSession:()=>true}, riveFile:file, file:{},
  ownsRiveFile:false, deferredRenderer:true
});
await p.resolveDeferredRendering();
assert.deepEqual(log,["claim"]);
p.releaseCurrentRiveFile(false);
assert.deepEqual(log,["claim"]);
p.file = {};
p.releaseCurrentRiveFile(true);
assert.deepEqual(log,["claim","release"]);
const q = Object.assign(new Probe(), {
  renderer:{}, riveFile:{...file,sessionClaimed:false},
  ownsRiveFile:false, deferredRenderer:true
});
const pending = q.resolveDeferredRendering();
q.destroyed = true;
await pending;
assert.deepEqual(log, ["claim","release","reimport false","discard"]);
console.log(log);
JS
```

Expect a warning about immediate rendering and then `claim, release, reimport false, discard`. The probe sets p.file again to simulate another active reference. A real reload must acquire that reference through the loader. The reload left the borrowed file alone. The teardown released the active reference. The pending import survived long enough to create a new object. This guard at lines 3838–3843 disposed it.

`../rive-wasm/js/src/rive.ts:3839–3843`

```ts
if (this.destroyed) {
  // cleanup() ran while we were importing; nothing will use this copy.
  immediate.destroyIfUnused();
  return;
}
```

Change `q.destroyed` to false. Predict which assertion fails. The last assertion now sees no discard. Inspect `q.ownsRiveFile` and `q.riveFile`. The replacement became the player's private import. The mock deliberately omits real native objects. No graphics memory allocation or release is measured here.

```mermaid
sequenceDiagram
    participant P as Player
    participant F as Original file
    participant C as Private copy
    participant R as Renderer
    P->>R: Check session support
    R-->>P: No attachment method
    P->>F: Reimport retained bytes
    alt Teardown while waiting
        F-->>P: Copy ready
        P->>C: Destroy unused copy
    else Still active
        F-->>P: Copy ready
        P->>C: Adopt copy
        P->>R: Continue in immediate mode
    end
```

## Decide what should survive

`pause` changes playback. `reset` replaces the artboard instances. `load` requests another load. `cleanup` ends the player's lifetime. In `src/rive.ts` lines 4980–5008 even a player created with automatic binding defaults to these choices on reset.

`../rive-wasm/js/src/rive.ts:4991–4992`

```ts
const autoplay = params?.autoplay ?? false;
const autoBind = params?.autoBind ?? false;
```

After resetting a lobby, reacquire its [instance and properties](08a-binding.md). A cached reference can still describe the outgoing scene. A direct call to cleanup on a shared RiveFile while a viewer draws can delete a needed session. Read the warning at lines 2397–2402 before managing shared files.

> **Key insight.** An object can remain reachable from JavaScript after its renderer has released the resources that made it usable. Plan disposal around the last active consumer.

High-level teardown at lines 4636–4669 stops extended reality sessions and scheduling, binds the context, removes instances and listeners, then detaches the session before releasing the file.

`../rive-wasm/js/src/rive.ts:4661–4666`

```ts
if (this.renderer) {
  this.renderer.detachSession?.();
}
this.releaseCurrentRiveFile(/* isTeardown */ true);
this.riveFile = null;
this.deleteRiveRenderer();
```

An advanced host must implement equivalent ownership explicitly. Delete a StateMachineInstance or LinearAnimationInstance before its Artboard. Release the File with `unref()`. A DeferredSession must outlive users of its factory and detach before deletion. See `src/rive_advanced.mjs.d.ts` lines 93–105, 299, 415, 750, 837, 1091 and 1503. Mixing `delete` and `unref` by guesswork can either strand a resource or release it twice. [The resource trace](10-resources.md) follows that problem down to an individual image.
