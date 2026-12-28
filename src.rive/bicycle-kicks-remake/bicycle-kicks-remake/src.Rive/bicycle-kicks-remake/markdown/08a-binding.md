# Which nickname changed, and when did the listener find out?

Two players can choose different nicknames while sharing one file. The critical choice is which **instance** each player receives. A view model describes the allowed data. An instance stores particular values. Binding connects that instance to an artboard or state machine so the artwork can use those values.

Start with [the lobby records](08-input.md). The examples here follow `../rive-wasm/js/src/rive.ts` at revision `9703d57`. The advanced declarations are in the adjacent `rive_advanced.mjs.d.ts`. A runnable test below uses the actual string wrapper with a substitute for its native property.

## Predict what the second screen will show

Give two players a card with a space for a name. A definition describes the blank spaces. An instance is a particular card. Two screens looking at the same card see the same edit. Two cards can both say Kai, yet changing one leaves the other alone. The diagram below describes a possible host arrangement. The supplied file establishes the Lobby definition. It does not establish a split screen.

A property is one named value on the card. A string is text. A Boolean has two values, true and false. A callback is a function you ask the player to call when something changes. To debug a missing update, first compare the cards, then check the callback.

## Choose the object that should change

The export has a ViewModel named Lobby with three properties. Imagine Alice editing a name on the left side of a split screen. If both panels use one instance, both read the same value. That is useful for a shared scoreboard. Two independent player profiles need distinct instances.

At lines 6352–6378 `defaultInstance()` requests a fresh copy of editor defaults. `instance()` starts with type defaults. For example, an authored name of Guest would survive the first operation. A string starts empty in the second. Guest is an example value. The supplied nickname record has no explicit string.

`../rive-wasm/js/src/rive.ts:6357–6363`

```ts
const runtimeInstance = this._viewModel.defaultInstance();
if (runtimeInstance !== null) {
  const viewModelInstance = new ViewModelInstance(runtimeInstance, null);
  createFinalization(viewModelInstance, runtimeInstance);
  return viewModelInstance;
}
return null;
```

The method can return null. Guard lookup results before building a chain of method calls. A new default copy also differs from the copy already bound to a player. A common bug is editing an unattached copy and waiting for the drawing to change.

```mermaid
flowchart TD
    D[Lobby definition] --> A[Default copy A]
    D --> B[Default copy B]
    A --> L[Left player]
    B --> R[Right player]
    A --> P[Left preview]
    L --> T[Nickname text]
    P --> U[Same nickname]
    R --> V[Independent nickname]
```

For automatic binding, lines 4006–4026 read the model assigned to the root artboard. They also start setting up global models. A global model lets several parts of the file consult the same named data.

`../rive-wasm/js/src/rive.ts:4008–4010`

```ts
const viewModel = this.file.defaultArtboardViewModel(rootArtboard);
if (viewModel !== null) {
  const runtimeInstance = viewModel.defaultInstance();
```

For manual binding, obtain a definition through `viewModelByName` and pass the selected copy to the player. Lines 6003–6010 show a surprising edge case. Passing null leaves the previous binding intact.

`../rive-wasm/js/src/rive.ts:6004–6009`

```ts
this.wake();
if (!viewModelInstance) {
  return;
}
this.setViewModelInstance(viewModelInstance);
this.bind();
```

Why have two operations? A caller can set the main instance and several global instances, then call `bind()` once. Rebinding after each change could temporarily connect a new lobby to an old shared profile. Lines 6029–6037 assign the native instance to each state machine or directly to the artboard.

`../rive-wasm/js/src/rive.ts:6031–6037`

```ts
if (this.animator.stateMachines.length > 0) {
  this.animator.stateMachines.forEach((stateMachine) =>
    stateMachine.instance.setViewModelInstance(runtimeInstance),
  );
} else {
  this.artboard.setViewModelInstance(runtimeInstance);
}
```

## Use a typed property

A property wrapper gives the host operations appropriate to its type. The string accessor at lines 6802–6808 requests a string explicitly. It can fail even when the path names a real property of another type.

`../rive-wasm/js/src/rive.ts:6803–6806`

```ts
const viewmodelInstanceValue = this.propertyFromPath(
  path,
  PropertyType.String,
);
```

| Lobby path | High-level wrapper | Operation | What a subscriber receives |
|---|---|---|---|
| nickname | ViewModelInstanceString | Read or set `value` | Current string |
| editing | ViewModelInstanceBoolean | Set true while editing | Current boolean |
| nextPlayer | ViewModelInstanceTrigger | Call `trigger()` | A callback with no value argument |

A trigger represents an occurrence. A boolean can stay true through many frames. Holding editing true until the user finishes makes sense. Keeping nextPlayer true would require a separate convention for clearing it. Lines 7246–7257 wake the owners and call the native trigger.

`../rive-wasm/js/src/rive.ts:7248–7251`

```ts
this.wakeOwners();
return (
  this._viewModelInstanceValue as rc.ViewModelInstanceTrigger
).trigger();
```

The same distinction helps when choosing other property types. Lines 7190–7590 define ViewModelInstanceNumber for a quantity, ViewModelInstanceEnum for a named choice and ViewModelInstanceColor for color changes. A ViewModelInstanceList holds model instances. A list notification tells the consumer to inspect the collection. It supplies no replacement array. ViewModelInstanceAssetImage, ViewModelInstanceAssetFont and ViewModelInstanceArtboard likewise notify without passing an asset. Re-read the appropriate state after notification.

## Exercise. Predict the callbacks from three writes

Run this from `../rive-wasm/js` using Node 26.15.1. The program reads lines 7091–7187 of the trusted checkout. It imports the real ViewModelInstanceValue and ViewModelInstanceString classes after removing TypeScript annotations. The simulated native property starts with its change flag set. The owner records wake requests.

Predict whether the listener receives Kai, whether registering twice duplicates a message and whether Ada survives the following write.

```sh
node --input-type=module <<'JS'
import {readFileSync} from "node:fs";
import {stripTypeScriptTypes} from "node:module";
import assert from "node:assert/strict";
const src = readFileSync("src/rive.ts","utf8").split("\n");
const code = stripTypeScriptTypes(src.slice(7090,7187).join("\n"));
const {ViewModelInstanceString} =
  await import("data:text/javascript,"+encodeURIComponent(code));
let wakes = 0, value = "Kai";
const native = {
  hasChanged:true, clearChanges(){this.hasChanged=false},
  get value(){return value},
  set value(v){value=v; this.hasChanged=true}
};
const owner = {
  internalWake(){wakes++},
  addToPropertyCallbacks(){}, removeFromPropertyCallbacks(){}
};
const name = new ViewModelInstanceString(native,owner);
const seen = [], record = v=>seen.push(v);
function poll(){ name.handleCallbacks(); name.clearChanges() }
name.on(record);
name.on(record);
poll();
assert.deepEqual(seen,[]);
name.value = "Ada";
name.value = "Sam";
poll();
name.off(record);
name.value = "Ali";
poll();
assert.deepEqual(seen,["Sam"]);
assert.equal(wakes,3);
console.log(wakes,seen,name.value);
JS
```

The result is `3 [ 'Sam' ] Ali`. The current name differs from the last name observed. The first subscription clears older changes at lines 7108–7117. The callback identity check rejects a duplicate registration of the same function.

`../rive-wasm/js/src/rive.ts:7111–7117`

```ts
if (this.callbacks.length === 0) {
  this._viewModelInstanceValue.clearChanges();
}
if (!this.callbacks.includes(callback)) {
  this.callbacks.push(callback);
  this._parentViewModel.addToPropertyCallbacks(this);
}
```

The setter at lines 7179–7182 wakes every owner before writing. Both writes occur before the same poll. When the callback runs it reads the current string.

`../rive-wasm/js/src/rive.ts:7180–7181`

```ts
this.wakeOwners();
(this._viewModelInstanceValue as rc.ViewModelInstanceString).value = val;
```

Insert `poll()` immediately after Ada. The first failing assertion should now show Ada and Sam. This isolates the sampling boundary. Next restore the original poll timing and replace `name.off(record)` with `name.off(v=>seen.push(v))`. The new function has a different identity. Ali now reaches the original callback. Keep the function reference for removal.

> **Key insight.** A changed flag answers whether the property needs attention. It cannot reconstruct every intermediate value. Keep an explicit history if every edit matters.

The advanced interface at lines 1649–1653 makes this responsibility visible.

`../rive-wasm/js/src/rive_advanced.mjs.d.ts:1649–1653`

```ts
export declare class ViewModelInstanceValue {
  get hasChanged(): boolean;
  clearChanges(): void;
  get name(): string;
}
```

The high-level owner at lines 6478–6488 first dispatches its subscribed properties, then clears their change flags. It visits children afterward. This is why the exercise separates notification from clearing. It tests JavaScript behavior with controlled changes. It does not test native equality checks or nested propagation.

## Relate a change to an event on the clock

A property callback and a reported event follow different paths. At lines 4244–4278 the player reads existing event reports before advancing that machine. A report generated during the new advance comes too late for that particular read.

`../rive-wasm/js/src/rive.ts:4245–4248`

```ts
const numEventsReported = stateMachine.reportedEventCount();
if (numEventsReported) {
  for (let i = 0; i < numEventsReported; i++) {
    const event = stateMachine.reportedEventAt(i);
```

A RiveEventPayload may describe a general occurrence or an OpenUrlEvent. At lines 4251–4267 the player dispatches EventType.RiveEvent before considering automatic handling of the web address. A listener receiving the event does not imply the browser opened anything. The automatic path requires the option to be enabled. It sanitizes the address and clicks an anchor only for a nonempty result other than the blank sentinel.

```mermaid
sequenceDiagram
    participant H as Player
    participant M as State machine
    participant L as Listeners
    loop Each playing machine
        H->>M: Read existing reports
        H->>L: Deliver available reports
        H->>M: Advance and apply
        H->>M: Drain semantic changes if enabled
    end
    H->>H: Update accessible overlay if needed
    H->>L: Loop then state then advance notifications
    H->>H: Poll focus and ensure controller interactions
    H->>L: Main property callbacks
    H->>L: Global property callbacks
```

Lines 4363–4388 perform loop, state and advance notifications before polling focus. Main properties precede global properties.

`../rive-wasm/js/src/rive.ts:4383–4387`

```ts
this._globalViewModelInstances.forEach((instance) => {
  if (instance) {
    instance.handleCallbacks();
  }
});
```

A pointer can prompt another advance between display refreshes. Count advances when debugging. A simple log containing only the display frame number can make two separate drains look simultaneous.

## Release what the host retained

Remove subscriptions before replacing the lobby. The player takes the new reference before releasing the previous one. This order protects a profile that gets assigned to itself. Lines 6044–6057 also remove the old wake callback and add the new one when settling is enabled. Lines 7124–7132 distinguish removing one callback from removing all of them. Passing no argument removes all callbacks on that wrapper. A caller that needs an instance beyond the owning file's cleanup can explicitly retain it and later release that extra reference. Lines 7018–7032 update both wrapper and runtime counts.

`../rive-wasm/js/src/rive.ts:7022–7023`

```ts
this._referenceCount++;
this._runtimeInstance?.incrementReferenceCount();
```

Pair each explicit increment with one decrement, including error exits. Retaining a profile cannot keep its old canvas alive. Rebind the surviving instance to its intended consumer. See [player teardown](06a-lifetime.md) and [accessible controls](08b-devices.md) for the remaining boundaries.

## Exercise. Try to clear the active lobby

Predict the outcome of replacing a valid profile with null. This test uses the public binding method from lines 6003–6010 and records calls to its collaborators. Run it in the same directory as the first exercise.

```sh
node --input-type=module <<'JS'
import {readFileSync} from "node:fs";
import {stripTypeScriptTypes} from "node:module";
import assert from "node:assert/strict";
const src = readFileSync("src/rive.ts","utf8").split("\n");
const code = "class Player {\n"+src.slice(6002,6010).join("\n")+"\n}";
const Player = Function(stripTypeScriptTypes(code)+"\nreturn Player")();
const steps = [];
const p = Object.assign(new Player(),{
  wake(){steps.push("wake")},
  setViewModelInstance(v){this.current=v;steps.push("set")},
  bind(){steps.push("bind")}
});
const original = {nickname:"Kai"};
p.bindViewModelInstance(original);
p.bindViewModelInstance(null);
assert.equal(p.current,original);
console.log(steps);
JS
```

The log contains `wake, set, bind, wake`. The first call passed the profile to the simulated setter. The second woke the player before returning. The assertion confirms that the original object survived. Replace null with a new profile and the identity assertion fails, even if both profiles have the same name. A player identity check based on visible text would miss that change. For a guest replacing another player, bind a fresh instance and remove the old subscriptions explicitly.
