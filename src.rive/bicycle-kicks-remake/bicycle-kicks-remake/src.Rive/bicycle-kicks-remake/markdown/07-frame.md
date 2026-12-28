# Trace a frame from the browser clock to the screen

The player makes three separate decisions on each callback. It decides how much time to advance, whether to draw, and whether to ask for another frame. A moving player, an unchanged menu and a pending image can give different answers. Follow one normal browser frame through the shared C++ runtime and the WebGPU graphics backend.

Start with [browser startup](06-web-host.md). See [input handling](08-input.md) for events between frames. The code paths below use the sibling directories `rive-wasm` and `rive-runtime`. The numbers describe a worked example. They are independent of the recording's frame rate.

## Read one tick of the clock

Picture a ball moving ten squares each second. One second contains 1,000 milliseconds. If the clock moves from 1,000 to 1,016, subtract first. The difference is 16 milliseconds. Divide by 1,000 to get 0.016 seconds. Multiply by ten to predict 0.16 squares of travel. This example uses a made-up speed to show how units cancel.

A frame is one chance to update the picture. An advance changes the game. A draw describes what to show. A flush hands work to the next graphics stage. A zero-time advance can change a selected button without moving the ball. A later draw can show that change.

## Request a callback once

A browser grants one callback per request. The player needs a new request to continue animation. In `rive-wasm/js/src/rive.ts:5746–5759`, `scheduleRendering()` leaves immersive display sessions to their own clock. On a normal page it checks for a loaded file, a selected artboard and an empty request slot.

`../rive-wasm/js/src/rive.ts:5751–5758`

```ts
if (this.runtime.requestAnimationFrame) {
  this.frameRequestId = this.runtime.requestAnimationFrame(
    this._boundDraw,
    this.renderer?.replaysOnWorker?.() === true,
  );
} else {
  this.frameRequestId = requestAnimationFrame(this._boundDraw);
}
```

The runtime can group requests. The second argument asks for worker pacing when the renderer replays on a worker. A worker is a browser execution context separate from the page's main thread. The runtime keeps distinct request numbers for the two groups. See `rive-wasm/wasm/js/animation_callback_handler.js:10–24`.

`../rive-wasm/wasm/js/animation_callback_handler.js:21–24`

```js
const flushingSubCallbacks = animationSubCallbacks;
mainAnimationCallbackID = 0;
lastAnimationSubCallbackID = 0;
animationSubCallbacks = new Map();
```

The old map contains the callbacks for this frame. The empty map receives requests for the next one. Suppose the game and a separate menu request callbacks before the same display interval. When the game schedules itself again, the added request cannot run during the current iteration. Lines 26–35 also catch errors per callback. A failure in the menu need not prevent the game callback from running.

```mermaid
flowchart TD
    A["Scheduled draw"] --> B["Clear request identifier"]
    B --> C{"Artboard exists?"}
    C -->|No| Z["Return"]
    C -->|Yes| D{"Settled and no submitted controller change?"}
    D -->|Yes| E["Request a frame only if needed, then return"]
    D -->|No| F{"Context restored?"}
    F -->|Yes| G["Reload context resources and return"]
    F -->|No| H{"Renderer accepts a frame?"}
    H -->|No| I["Schedule a retry and return"]
    H -->|Yes| J["Compute elapsed seconds"]
    J --> K["Advance and report changes"]
    K --> L["Check surface and drawing conditions"]
    L --> M["Decide whether to continue"]
```

The diagram follows a timestamped page callback. The immediate `draw(null)` path can wake a settled instance without advancing its clock. At `rive-wasm/js/src/rive.ts:4395–4434`, the player clears the request identifier before checking the artboard. A renderer that cannot accept a frame has a separate retry path.

`../rive-wasm/js/src/rive.ts:4431–4434`

```ts
if (this.renderer?.acceptsFrame?.() === false) {
  this.scheduleRendering();
  return;
}
```

The return precedes the time update. This differentiates a skipped callback from a callback that advanced game time and decided to omit drawing.

## Convert the browser timestamp to seconds

Browser timestamps use milliseconds. The state machine accepts seconds. In `rive-wasm/js/src/rive.ts:4442–4467`, the first timestamp initializes a reference time. The batch also records `performance.now()`. The player uses the later time when initializing the reference. A subsequent timestamp that precedes the reference resets the reference to that timestamp.

`../rive-wasm/js/src/rive.ts:4455–4456`

```ts
const frameTime =
  time === null ? this.lastRenderTime : Math.max(time, this.lastRenderTime);
```

`../rive-wasm/js/src/rive.ts:4466–4467`

```ts
const elapsedTime = (frameTime - this.lastRenderTime) / 1000;
this.lastRenderTime = frameTime;
```

For this example, assume that the first batch starts at exactly 1000 milliseconds.

| Callback | Previous reference after initialization | Frame time | Elapsed seconds |
|---|---:|---:|---:|
| First display callback | 1000 | 1000 | 0 |
| Next display callback | 1000 | 1016 | 0.016 |
| Immediate draw with null time | 1016 | 1016 | 0 |
| Late display callback | 1016 | 1050 | 0.034 |
| First callback after a hidden interval | 7000 | 7000 | 0 |

The last row follows `_onPageVisibilityChange()` at lines 5768–5785. The handler cancels any pending request when the page becomes hidden. It clears the time reference. On return, it checks the stop flag and current demand for frames. This avoids sending several seconds of hidden time through a single visible kick.

## Advance each time source once

The player separates standalone timelines from state machines. At `rive-wasm/js/src/rive.ts:4207–4238`, `advanceAndReportChanges` finds playing animations and animations that need a seek. It places seeks first. It advances each animation, counts completed loops and applies its result with weight 1.

`../rive-wasm/js/src/rive.ts:4217–4221`

```ts
animation.advance(elapsedTime);
if (animation.instance.didLoop) {
  animation.loopCount += 1;
}
animation.apply(1.0);
```

For active machines, the player first reads events waiting in the report queue. It then advances the machine at lines 4243–4279. A newly reported event can therefore reach the page on a later pass. The Boolean expression asks whether the machine still needs time.

`../rive-wasm/js/src/rive.ts:4278–4280`

```ts
if (stateMachine.advanceAndApply(elapsedTime) !== false) {
  needsAdvance = true;
}
```

The binding at `rive-wasm/wasm/src/bindings.cpp:1222–1226` calls `self.advanceAndApply(seconds)`. The TypeScript player also contains a separate artboard call at `rive-wasm/js/src/rive.ts:4359–4361`.

`../rive-wasm/js/src/rive.ts:4359–4361`

```ts
if (this.animator.stateMachines.length == 0) {
  this.artboard.advance(elapsedTime);
}
```

**Key insight.** A state machine advances its artboard internally. A second unrestricted call could advance a nested animation twice. This guard checks the complete list of machines. Pausing a machine does not remove it from that list.

The remaining operations at lines 4364–4388 report loops, state changes and advance callbacks. They reconcile focus and controller handling. The player then invokes callbacks on the local and global view models. A callback can change the state again. This matters when the player decides whether to stop.

## Stabilize one machine without spending more game time

The C++ state machine first polls pending work. In `rive-runtime/src/animation/state_machine_instance.cpp:7025–7060`, `advanceAndApply(float seconds)` gives completed image and network work a chance to resolve. A watermark can hold the artboard at time zero. A machine waiting only for asynchronous work can skip repeated computation while retaining its next callback.

The inner overload at lines 7185–7206 first advances the machine. It then advances the root artboard, including nested content.

`../rive-runtime/src/animation/state_machine_instance.cpp:7192–7192`

```cpp
bool keepGoing = this->advance(seconds, true) || seconds == 0.0f;
```

`../rive-runtime/src/animation/state_machine_instance.cpp:7200–7206`

```cpp
if (m_artboardInstance->advanceInternal(
          seconds,
          AdvanceFlags::IsRoot | AdvanceFlags::Animate |
              AdvanceFlags::AdvanceNested | AdvanceFlags::NewFrame))
  {
    keepGoing = true;
  }
```

An animation can alter a position, which can affect layout, which can change focus eligibility. The runtime calls such pending changes dirt. The loop at lines 7208–7247 gives dependent work up to five rounds. It updates the artboard, processes focus requests and tries state changes. When the machine changes state, it uses the following call.

`../rive-runtime/src/animation/state_machine_instance.cpp:7230–7230`

```cpp
this->advance(0.0f, false);
```

The next artboard update also receives zero seconds. If neither component changes nor layout work remain, the loop exits early. An incoming step of 0.016 seconds can therefore produce several updates without adding 0.016 seconds at each iteration. Lines 7248–7254 finish pending focus requests. See [timeline sampling](09-animation.md) for the work within an animation state.

## Decide whether a visible draw is necessary

A positive canvas size is a precondition for a normal draw. The player sets `_needsRedraw` when the surface has no area. It can then repaint on a later callback. See `rive-wasm/js/src/rive.ts:4476–4513`.

Settling means the player believes it can wait for new work. Lines 4226–4238 start with a conservative rule. An active standalone animation or an empty list of playing machines requests more time. Otherwise the machine results can request it. Controller changes arrive before the machine advances.

At lines 4476–4496 settling also needs a timestamp, positive elapsed time, a surface and the feature enabled. An immersive frame cannot settle here. A callback with zero elapsed seconds can draw but cannot prove the next timed advance will be idle.

The player compares wake and asset generations before and after advance. A generation is a counter that changes when new work arrives. Suppose the machine requests no further time. A callback that changes a bound value can still change the wake generation. The frame then fails the settling test.

The draw decision also checks whether the renderer has deferred commands. A deferred command records work for later execution. At lines 4106–4108, the player asks the rendering session whether the current frame contains recorded work.

`../rive-wasm/js/src/rive.ts:4107–4107`

```ts
return this.riveFile?.deferredSession?.recordedThisFrame() ?? false;
```

The player checks this before clearing. Clearing opens the session's recording window. A check after clearing would detect the clear itself. Once drawing is required, lines 4512–4546 clear the renderer, save its state, align the artboard, draw it, restore state and flush. The alignment at lines 4595–4609 takes the layout rectangle, artboard bounds, pixel ratio and layout scale.

## Draw a canvas inside another surface

An internal canvas can receive content before the host draws the result on screen. This capability matters to a scripted game that uses a rendered scene together with vector elements. The diagram describes the immediate content path in `rive-wasm/wasm/src/bindings_webgpu.cpp:1225–1259`. The game's precise pass sequence remains unmeasured.

```mermaid
sequenceDiagram
    participant R as WebGPU renderer
    participant C as Render context
    participant Q as Device queue
    R->>C: Flush outer target to encoder
    R->>R: Save outer frame and push canvas
    R->>C: Begin content frame
    R->>C: Flush content to canvas target
    R->>R: Copy saved frame and select preserveRenderTarget
    R->>R: Pop canvas before resuming
    R->>C: Resume outer frame
    R->>C: Flush screen work
    R->>Q: Submit recorded commands
```

The diagram shows one inline canvas with space left in the command encoder. Earlier submissions can split a more complex frame. The renderer keeps a stack of canvas passes. The underlying render context has one open frame at a time. If the requested canvas has no backing target, `beginCanvasContent` returns a null pointer and lets the caller draw vectors. At lines 1254–1259, the following assignment protects the image that was already on the outer target.

`../rive-wasm/wasm/src/bindings_webgpu.cpp:1256–1256`

```cpp
resumed.loadAction = gpu::LoadAction::preserveRenderTarget;
```

A command encoder records graphics operations. A flush can add commands to this encoder without sending them immediately. At lines 1018–1025, the renderer checks a ring of upload buffers. The ring holds three entries in `rive-runtime/renderer/include/rive/renderer/gpu.hpp:89`. It submits pending reads before the next upload can overwrite a buffer.

`../rive-wasm/wasm/src/bindings_webgpu.cpp:1020–1023`

```cpp
if (m_flushesInEncoder == gpu::kBufferRingSize)
{
    submitEncoder();
}
```

An additional limit at lines 988–999 permits at most one Ore graphics frame in an encoder. Ore is the runtime layer for scripted graphics commands. At lines 976–985, submission completes the command buffer, queues it and resets the counters.

`../rive-wasm/wasm/src/bindings_webgpu.cpp:980–982`

```cpp
wgpu::CommandBuffer commands = m_encoder.Finish();
m_queue.Submit(1, &commands);
m_encoder = nullptr;
```

The deferred branch at lines 1098–1108 calls `deferredFlush` when a session exists. The inline replay path at lines 1915–1942 checks the recorded target frame, replays into a frame sink and submits. A sink accepts recorded commands for the selected output. This path can submit script work even when no screen content was produced.

## Finish the batch and decide whether to sleep

After the draw, `rive-wasm/js/src/rive.ts:4551–4589` updates a rolling second of timing samples. A settled player clears its time reference. A renderer that still needs frames can keep the loop alive if a surface exists and rendering has not been explicitly stopped.

At `rive-wasm/wasm/js/webgpu_renderer.js:321–325` the batch callback calls `frameEnd`. The shared helper at `rive-wasm/wasm/js/shared.js:3–12` calls the script boundary after renderer work. In `rive-runtime/src/wasm/web/rive_script_runner.mjs:4411–4422`, this operation skips machines in an external call and collects warning strings from the others. This gives script memory management a consistent point after the batch.

A frozen score and a black screen require different checks. For a frozen score, inspect time, the selected machine and settling. For a black screen with advancing events, inspect surface size and device loss. At `rive-wasm/wasm/src/bindings_webgpu.cpp:931–963` the renderer can draw into a temporary texture when the surface supplies no usable texture. Successful command submission alone cannot prove presentation.

Continue to [focus and events](08-input.md) or [asset lifetime](10-resources.md).
