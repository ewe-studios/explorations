# Give the same canvas a voice, a controller and a headset

A menu button can look correct and still be impossible to find with a screen reader. A controller can keep moving a character after focus leaves the game. A headset can resume after a long pause and send a huge elapsed time into the simulation. Each failure involves information the picture alone cannot carry.

This chapter follows the optional browser services in `../rive-wasm/js/src` at revision `9703d57`. These are capabilities of that source tree. The recording cannot establish that the supplied game implements an accessible menu or a headset mode. Start with [input and focus](08-input.md) and [event ordering](08a-binding.md).

## Try three questions about a button

Close your eyes. How would you find Play? The browser needs its name and what it does. Keep your eyes closed and push a controller stick. Where should the player move when you switch windows? The old game should see the stick return to rest. Now imagine looking around inside a headset. Which direction should the next picture face? The browser needs a recent measurement of your head position and direction.

A semantic tree groups controls by meaning. A controller axis is one direction of travel along a line. A headset pose describes position and orientation. All three can change without changing the drawing instructions for the Play button.

## Describe a button separately from painting it

A semantic node describes what an element means. It can represent a button with a label, a location and an action. The browser cannot infer that meaning from a patch of yellow pixels. The Rive player can build a separate tree from information supplied by the runtime.

In `rive.ts` lines 3218–3230 an application can turn on semantics after startup. The wake matters if drawing has settled and no other work is pending.

`../rive-wasm/js/src/rive.ts:3218–3222`

```ts
public enableSemantics(): void {
  this.wake();
  this.semanticsMode = SemanticMode.Enabled;
  this.activateSemantics();
}
```

After advancing a state machine, lines 4286–4294 drain a difference record. A difference record describes what changed since the previous update. It saves the host from reconstructing the entire tree on each frame.

`../rive-wasm/js/src/rive.ts:4287–4293`

```ts
const diff = stateMachine.drainSemanticsDiff();
if (diff) {
  if (!this._semanticTree) {
    this._semanticTree = new SemanticTreeModel();
  }
  this._semanticTree.applyDiff(diff);
}
```

The advanced definitions at `rive_advanced.mjs.d.ts` lines 1569–1610 distinguish SemanticsDiffNode, SemanticsBoundsUpdate and SemanticsChildrenUpdate. Moving a button changes its bounds. Moving it into another group also changes how a user navigates the menu.

```mermaid
flowchart LR
    A[State machine] --> B[SemanticsDiff]
    B --> C[SemanticTreeModel]
    C --> D[Structure and labels]
    C --> E[Bounds and positions]
    D --> F[Accessible page overlay]
    E --> F
    F --> G[Browser accessibility tree]
```

The model in `semantics/semanticTreeModel.ts` lines 141–260 processes removals before additions. Then it handles moves, child lists, semantic fields and geometry. An update for an unknown node cannot create a complete button. The geometry loop skips it.

`../rive-wasm/js/src/semantics/semanticTreeModel.ts:250–256`

```ts
for (const n of diff.updatedGeometry) {
  const existing = this._nodesById.get(n.id);
  if (!existing) continue;
  if (!geometryFieldsDiffer(existing, n)) continue;
  applyGeometry(existing, n);
  markGeometry(n.id);
}
```

Separate version counters let the overlay distinguish changed meaning from changed position.

`../rive-wasm/js/src/semantics/semanticTreeModel.ts:258–260`

```ts
if (!semanticChanged && !geometryChanged) return;
if (semanticChanged) this._semanticVersion++;
if (geometryChanged) this._geometryVersion++;
```

Predict what happens when Quick Play slides ten pixels while the label stays unchanged. A pure bounds change increments only the geometry version. Send the identical rectangle again and neither version changes. Remove the button and then send only a rectangle. The button stays absent. It needs an addition carrying its semantic content.

In `semantics/accessibilityOverlay.ts` lines 422–423 the browser receives a region with a configurable label. Lines 994–1023 assign roles and labels to individual controls. Lines 1073–1082 use text content for ordinary reading.

`../rive-wasm/js/src/semantics/accessibilityOverlay.ts:422–423`

```ts
container.setAttribute("role", "region");
container.setAttribute("aria-label", this.semanticsOptions?.riveCanvasLabel ?? "Rive animation");
```

The overlay also carries actions back into the game. At `rive.ts:4293–4357` the player requires a semantic tree, an active machine and a page canvas. When creating the overlay it connects actions and focus requests to the first active machine. A changed layout can require a new alignment transform even when labels stay the same. This prevents the accessible target from remaining at the old screen position after a resize.

A region named Bicycle Kicks helps identify the canvas. It still leaves each control needing its own meaning. For a browser acceptance test, inspect `player.semanticTree` after advance and count the selectable actions. Then test reading order, activation and nickname editing with a screen reader. A nonempty tree alone cannot prove accessibility.

## Keep a controller connected while releasing its inputs

A controller supplies a snapshot of its buttons and axes. The host remembers the last state it sent. This lets it send only changes. It must forget that history when a new state machine takes over. Otherwise an unchanged connected controller could remain invisible to the new scene.

In `utils/gamepadInteractions.ts` lines 201–210 a machine change clears the snapshot and failure count.

`../rive-wasm/js/src/utils/gamepadInteractions.ts:207–209`

```ts
this.stateMachine = stateMachine;
this.lastSentPads.clear();
this.submitFailures = 0;
```

When `gamepadOptions.requireFocus` is enabled, lines 214–218 replace observed positions with resting values outside the focused player.

`../rive-wasm/js/src/utils/gamepadInteractions.ts:215–218`

```ts
if (this.params.requireFocus && !this.params.isFocusWithin()) {
  // Keep devices connected but release everything they hold.
  pads = pads.map(restState);
}
```

Imagine holding right while moving focus to the nickname form outside that player. Simply stopping delivery would leave the last value pointing right. Reporting rest first gives the simulation a release. The distinction matters on a page with several canvases.

Lines 219–237 send the changed records together. A rejected batch clears the remembered devices because the receiver may have stopped at the first bad record. Three consecutive failures disable polling for that machine. Check the threshold at lines 16 and 192.

`../rive-wasm/js/src/utils/gamepadInteractions.ts:224–227`

```ts
if (stateMachine.submitGamepadsFromBuffer(this.encoder.end())) {
  this.submitFailures = 0;
  return true;
}
```

## Exercise. Find a replay that changes after recording

In `utils/gamepadBatchEncoder.ts` lines 1–34 the version occupies four bytes. Each update adds twelve. The record includes a device ID, a category, an index and a floating point value. The encoder can describe up to 32 buttons and 16 axes in a connection record.

Lines 114–116 return a view into an existing allocation.

`../rive-wasm/js/src/utils/gamepadBatchEncoder.ts:114–116`

```ts
public end(): Uint8Array {
  return this.bytes.subarray(0, this.offset);
}
```

Predict what a saved view reports after another poll. Run this from `../rive-wasm/js` on Node 26.15.1. The small substitution converts the three numeric TypeScript enums into JavaScript objects because Node's type stripper handles only erasable syntax. The encoder methods run unchanged.

```sh
node --input-type=module <<'JS'
import {readFileSync} from "node:fs";
import {stripTypeScriptTypes} from "node:module";
import assert from "node:assert/strict";
const src = readFileSync("src/utils/gamepadBatchEncoder.ts","utf8");
const js = stripTypeScriptTypes(src.replace(
  /export enum (\w+) \{([^}]+)\}/g,
  (_,name,fields)=>"export const "+name+"={"+fields.replaceAll("=",":")+"};"
));
const {GamepadBatchEncoder,GamepadChangeKind} =
  await import("data:text/javascript,"+encodeURIComponent(js));
const pad = new GamepadBatchEncoder();
pad.begin();
pad.update(7,GamepadChangeKind.Axis,0,0.75);
const first = pad.end(), saved = first.slice();
pad.begin();
pad.update(7,GamepadChangeKind.Axis,0,-0.25);
const read = b=>new DataView(b.buffer,b.byteOffset,b.byteLength).getFloat32(12,true);
console.log(first.length,read(saved),read(first));
assert.equal(read(saved),0.75);
assert.equal(read(first),-0.25);
JS
```

Expect `16 0.75 -0.25`. The update value starts twelve bytes into the batch. Count four version bytes, one record type, four device identifier bytes and one each for count, kind and index. Four value bytes bring the total to sixteen. Version 2 uses little-endian order. This means the least significant byte comes first. See `../rive-runtime/include/rive/input/gamepad_batch.hpp:10–20`. The copied bytes remember the first position. The original view now reads the second. Replace `first.slice()` with `first` and the first assertion fails. This is an ownership bug that can make a replay disagree with the player even when both simulations use identical physics.

> **Key insight.** A view describes where to read. A snapshot preserves what was there. A recorder must copy reusable input data before the next poll.

## Let the headset own frame timing

WebXR is the browser interface for extended reality (XR). It supplies immersive views and input through the browser. A headset needs camera information at the time a frame will appear. The ordinary page clock cannot supply those views. At `rive.ts` lines 3133–3136 enabling XR selects deferred rendering while keeping replay on the page.

`../rive-wasm/js/src/rive.ts:3135–3136`

```ts
this.deferredRenderer = !!params.enableGPUCanvas || this.xr;
this.useReplayWorker = (params.useReplayWorker ?? true) && !this.xr;
```

Use `xrMode()` to decide whether to offer a button. In `xr_driver.ts` lines 128–143 a missing browser interface gives null. The room branch checks immersive augmented reality. The remaining route checks virtual reality.

`../rive-wasm/js/src/xr_driver.ts:139–142`

```ts
if (room && (await has("immersive-ar"))) {
  return "room";
}
return (await has("immersive-vr")) ? "vr" : null;
```

Call `enterXR` from a user action. Lines 5623–5633 of `rive.ts` require a loaded, XR-enabled instance with a renderer and a session. A missing prerequisite produces XRUnavailableError. Support detection alone cannot guarantee that a session request succeeds.

```mermaid
flowchart TD
    A[User activates headset button] --> B{Session available?}
    B -->|No| C[Keep page controls]
    B -->|Yes| D[Request chosen mode]
    D -->|Room request gives NotSupportedError| E[Try virtual reality]
    D -->|Other refusal| C
    D -->|Success| S[Initialize session and rendering layer]
    S -->|Success| F[Headset frame callback]
    S -->|Failure| C
    E -->|Success| S
    E -->|Failure| C
    F --> J[Request next frame]
    J --> K{Pose and images available?}
    K -->|No| F
    K -->|Yes| G[Latch views and inputs]
    G --> H[Draw frame]
    H -->|Session still active| F
    H -->|Exit| C
```

At `xr_driver.ts` lines 209–220 a specific failure allows a second request.

`../rive-wasm/js/src/xr_driver.ts:213–215`

```ts
mode === "immersive-ar" && error?.name === "NotSupportedError"
  ? xr.requestSession("immersive-vr", init)
  : Promise.reject(error),
```

A permission refusal takes the error route. Keep the ordinary controls available and describe the failure to the user. At lines 345 and 466–477 the driver schedules another headset frame and passes predicted display time in seconds alongside dimensions, clipping distances and view data.

`../rive-wasm/js/src/xr_driver.ts:471–471`

```ts
(frame.predictedDisplayTime ?? time) / 1000,
```

The headset requests the next callback before looking for the current pose. A missing pose marks the frame missed. At `xr_driver.ts:490–501`, a missed frame or a gap longer than 1,000 milliseconds marks the next frame as resumed. The player receives the callback time in milliseconds. Separately the session receives predicted display time in seconds, falling back to callback time when the prediction is absent.

A prediction of 12,500 milliseconds becomes 12.5 seconds. That is a timestamp. Advancing the game by that amount would create a huge jump. Calculate a difference between successive timestamps. The resume branch at `rive.ts` lines 5639–5643 resets the prior render time so an interruption does not count as gameplay.

Use `exitXR()` to end the session and `inXR` to inspect its state at lines 5736–5743. The [teardown exercise](06a-lifetime.md) covers removal during asynchronous work. The controller test here verifies byte ownership only. Actual headset timing, browser focus, assistive technology and hardware input still require device tests.

## Exercise. Detect available modes without a headset

Run this in the same directory as the gamepad exercise. It extracts `xrModeFor` from lines 128–143 and gives the function its own simulated browser object. The real browser and its permissions remain untouched. Predict the answer for a room request on hardware that supports only immersive virtual reality.

```sh
node --input-type=module <<'JS'
import {readFileSync} from "node:fs";
import {stripTypeScriptTypes} from "node:module";
import assert from "node:assert/strict";
const src = readFileSync("src/xr_driver.ts","utf8").split("\n");
const code = stripTypeScriptTypes(src.slice(127,143).join("\n"));
const browser = {};
const choose = Function("navigator",code.replace("export ","")+"\nreturn xrModeFor")(browser);
const session = {xrPreferredBlendMode:()=>1};
assert.equal(await choose(session,"room"),null);
browser.xr = {isSessionSupported:async mode=>mode==="immersive-vr"};
assert.equal(await choose(session,"room"),"vr");
browser.xr.isSessionSupported = async ()=>true;
assert.equal(await choose(session,"room"),"room");
console.log("null -> vr -> room");
JS
```

The result is `null -> vr -> room`. The second result demonstrates why a button should describe the available mode. Change the final simulated probe to throw an error. The helper treats the rejected promise as a negative capability check. The last assertion should now receive null. This verifies the decision before a session request. The actual request can still fail after a positive capability check.
