# Choose the right browser controls for a Rive scene

Imagine opening a soccer game and seeing a moving picture. You press S. Nothing happens. Before changing the keyboard code, ask which part of the file started. The browser can play a timeline without starting the state machine that handles input.

A timeline is a list of changes arranged by time. A state machine chooses behavior according to the current situation. An artboard groups the picture and behavior. A canvas is the browser surface that receives the drawing. A player connects them. An instance is one working copy. A second player can have a different score while reading the same file.

This chapter covers the high-level TypeScript application programming interface of the Rive class. All excerpts use `../rive-wasm/js/src/rive.ts` at revision `9703d57c3c1dc1d7c954a947f52c1164b5239937`. A number range after a method below refers to that file. The index at the end checks coverage. See [browser startup](06-web-host.md) for the lower-level runtime.

## Choose what starts

The supplied file contains a 1280 by 720 artboard named Bicycle Kicks. Its records include a linear animation and the state machine Café Corner. See lines 140 and 173–174 of the output from `python3 design/inventory.py 81*.riv` in the project root. The editable remake has different names. These records cannot establish which settings the original publisher chose.

With this browser revision, a host that wants the original machine should request `artboard: "Bicycle Kicks"` and `stateMachine: "Café Corner"`. Set `autoplay: true` for immediate play. Use `autoBind: true` for the default data instances. An imported file with scripted graphics can also need deferred rendering. Check [resource ownership](06a-lifetime.md) before selecting a backend.

Read `?` after a parameter name as optional. The expression `a ?? b` uses the second value only if the first is missing or null. In contrast, `!!a` converts a value to true or false. An empty string yields false. This matters when choosing a machine.

`../rive-wasm/js/src/rive.ts:2263–2273`

```ts
  if (stateMachine) {
    return {
      startingAnimationNames: [],
      startingStateMachineNames: [stateMachine],
    };
  }
  return {
    startingAnimationNames: mapToStringArray(animations),
    startingStateMachineNames: mapToStringArray(stateMachines),
  };
};
```

A nonempty singular name wins even when older lists are present. Warnings for the older parameters happen before that choice. Without a singular name, each old parameter becomes a list. A missing parameter becomes an empty list. An empty string passed to the old list helper becomes a list containing one empty string. See lines 2251–2262 and 7662–7670.

`../rive-wasm/js/src/rive.ts:3990–4004`

```ts
let instanceNames: string[];
if (animationNames.length > 0 || stateMachineNames.length > 0) {
  instanceNames = animationNames.concat(stateMachineNames);
  this.animator.initLinearAnimations(animationNames, autoplay);
  this.animator.initStateMachines(stateMachineNames, autoplay, this._semanticsActive);
} else {
  instanceNames = [this.animator.atLeastOne(autoplay, false, this._semanticsActive)];
}
// Queue up firing the playback events
this.taskQueue.add({
  event: {
    type: autoplay ? EventType.Play : EventType.Pause,
    data: instanceNames,
  },
});
```

**Key insight.** Omitting all names calls atLeastOne. The first timeline has priority in this revision. The file's default machine identifier does not override that branch. The warning describes a possible future change. Pin the current behavior to this revision.

`../rive-wasm/js/src/rive.ts:1067–1096`

```ts
public atLeastOne(playing: boolean, fireEvent = true, semanticsActive = false): string {
  let instancedName: string;
  if (this.animations.length === 0 && this.stateMachines.length === 0) {
    if (this.artboard.animationCount() > 0) {
      // Warn only when the v3 default would actually change what plays
      if (this.artboard.stateMachineCount() > 0) {
        warnOnce(
          DeprecationKeys.defaultStateMachine,
          "No `stateMachine` was specified, so the artboard's first linear animation is playing by default. " +
            "In the next major version, the artboard's state machine will be played by default instead when one exists. " +
            "Pass the `stateMachine` parameter to adopt that behavior now.",
        );
      }
      // Add the first animation
      this.add(
        [(instancedName = this.artboard.animationByIndex(0).name)],
        playing,
        fireEvent,
      );
    } else if (this.artboard.stateMachineCount() > 0) {
      // Add the first state machine
      this.add(
        [(instancedName = this.artboard.stateMachineByIndex(0).name)],
        playing,
        fireEvent,
        semanticsActive,
      );
    }
  }
  return instancedName;
```

A named machine follows another path. The player first tries the machine by name. If that fails, it tries a linear animation of the same name. Failure of both produces an error. An ordinary missing animation requested through the older animation list only logs an error. See lines 842–916. The initial Play or Pause event contains requested names in that branch. Check the running instances before trusting the event.

## Select the inputs for construction

Use `new Rive(params)` with a RiveParameters object. The older static `Rive.new(params)` warns and delegates at lines 3202–3208. Supply a canvas and one source. The constructor starts asynchronous work. The returned object is available before loading finishes.

| Constructor option | Default and decision |
|---|---|
| canvas | Required page canvas or offscreen canvas. Keyboard setup needs a page canvas and a window. |
| riveFile, src, buffer | A supplied initialized RiveFile takes precedence. Otherwise a truthy source address takes precedence over the binary buffer. |
| artboard, stateMachine | No names by default. The default artboard and the selection rule above apply. |
| animations, stateMachines | Deprecated lists or strings. Absent means empty. |
| autoplay, autoBind | Both false. One starts time. The other installs default model data. |
| layout | A new Layout uses Fit.Contain, Alignment.Center and scale 1. Its initial coordinates are zero. |
| enableRiveAssetCDN | True. Permits asset loading from the content delivery network. A local buffer alone gives no offline guarantee. |
| assetLoader, cloud | Absent. An asset callback receives an asset and bytes. Return true to handle it, false for normal loading. Cloud settings belong to the import. |
| deferDecoding | False. True allows some data to wait until first use. A shared file keeps its own import choices. |
| useOffscreenRenderer | False. Selects a shared WebGL 2 context. Other packages ignore it. Incompatible with deferred rendering. |
| enableGPUCanvas | False. Requests deferred drawing for graphics processing unit canvas content. |
| xr, useReplayWorker | Extended reality defaults off. Worker use defaults allowed. Extended reality requests deferred drawing and prevents worker replay for this player. |
| enableInkbleed | False. Opt in to edge smoothing at construction. See the renderer limits below. |
| drawingOptions, enableSettling | DrawOnChanged and false. Omitting unchanged pictures differs from stopping time updates. |
| enablePerfMarks | False. Turning it on also enables marks on the shared runtime loader. |
| shouldDisableRiveListeners, shouldDisableGamepad | Both false. The first can suppress all player input setup. The second isolates controllers. |
| isTouchScrollEnabled, enableMultiTouch | Both false. Choose whether drags can scroll and whether to deliver more than the first touch. |
| dispatchPointerExit, enablePointerLock | Both true. Permit exit dispatch and requests for browser pointer lock. |
| tabIndex | Unset. If keyboard setup finds a missing or invalid tab position, it uses the configured value or zero. |
| focusOptions, gamepadOptions | allowFocusInterrupt and requireFocus both default false. |
| semanticsMode, semanticsOptions | Disabled. The default accessible region label is Rive animation. |
| automaticallyHandleEvents | False and deprecated. Enabling it can produce browser actions such as following a reported address. |

Check these choices at lines 270–278, 1736–2032, 2911–2954, 3031–3049, 3081–3189, 3272–3287 and 3511–3529. The callback parameters appear in the events section below.

`../rive-wasm/js/src/rive.ts:3112–3119`

```ts
this.dispatchPointerExit =
  params.dispatchPointerExit === false
    ? params.dispatchPointerExit
    : this.dispatchPointerExit;
this.enableMultiTouch = !!params.enableMultiTouch;
this.enablePointerLock = params.enablePointerLock !== false;
this.drawOptimization = params.drawingOptions ?? this.drawOptimization;
this._enableSettling = !!params.enableSettling;
```

`../rive-wasm/js/src/rive.ts:3131–3138`

```ts
this._focusOptions = params.focusOptions ?? this._focusOptions;
this._tabIndex = params.tabIndex ?? null;
this.xr = !!params.xr;
if (this.xr) RuntimeLoader.setXRCompatible(true);
this.deferredRenderer = !!params.enableGPUCanvas || this.xr;
this.useReplayWorker = (params.useReplayWorker ?? true) && !this.xr;
this._inkbleedCapable = !!params.enableInkbleed;
this._inkbleed = this._inkbleedCapable;
```

The graphics settings request capabilities. A player can load successfully after an immediate rendering fallback. Read `deferredRendererActive` for the renderer's answer. The getter defaults to false without the hook. The `pendingShaderBuilds` count defaults to zero without its hook. Zero alone cannot prove that every shader compiled. See lines 4729–4743.

## Diagnose a failed load

`../rive-wasm/js/src/rive.ts:3288–3295`

```ts
if (this.destroyed) {
  return;
}
// Validated before any state changes, so a call with no source leaves a
// running instance untouched.
if (!src && !buffer && !riveFile) {
  throw new RiveError(Rive.missingErrorMessage);
}
```

Missing sources throw synchronously. A later failure belongs to another path. Register onLoadError during construction to see runtime and scene failures. A listener is a function that receives a notification. Throwing inside a Load listener can prevent later listeners in the same dispatch from running. The player catches that error and continues the startup path.

```mermaid
flowchart TD
    A[Initialize live player] --> B{A source exists?}
    B -->|No| C[Throw immediately]
    B -->|Yes| D[Await runtime and optional device initialization]
    D -->|Runtime fails| E[Emit LoadError]
    D -->|Runtime ready and player alive| F[Create renderer]
    F -->|Fails| E
    F -->|Success| G[Import own file or use supplied file]
    G --> H[Resolve rendering mode if needed]
    H --> I[Get file instance and initialize artboard]
    G -->|Import error| E
    H -->|Resolution error| E
    I -->|Scene error| E
    I -->|Success| J[Mark loaded and deliver Load]
    J --> K[Advance paused machines with zero seconds]
    K --> L[Allow playback and drain queued tasks]
    L --> M[Request draw and finish setup]
```

The browser obtains the bytes in RiveFile.loadRiveFileBytes, lines 2490–2495. The file wrapper can fetch the bytes and wait for the runtime concurrently. Its own init() rejects after a LoadError when loading fails. The outer player instead reports failure through an event. See lines 2516–2561.

`../rive-wasm/js/src/rive.ts:2490–2494`

```ts
private async loadRiveFileBytes(): Promise<ArrayBuffer> {
  if (this.enablePerfMarks) performance.mark('rive:fetch-riv:start');
  const bufferPromise: Promise<ArrayBuffer> = this.src
    ? loadRiveFile(this.src)
    : Promise.resolve(this.buffer);
```

The diagram follows a player that remains alive. Lines 3343–3356 turn either result of the optional initWebGPU call into a runtime reference. The renderer attempt then determines whether drawing can proceed. A null renderer or a thrown renderer error reaches LoadError. A missing artboard produces a different error.

`../rive-wasm/js/src/rive.ts:3963–3970`

```ts
const rootArtboard = artboardName
  ? this.file.artboardByName(artboardName)
  : this.file.defaultArtboard();

// Check we have a working artboard
if (!rootArtboard) {
  throw new RiveError("Invalid artboard name or no default artboard");
}
```

The private initData routine creates and awaits a RiveFile only when the player owns the import. A supplied file should already have finished its own init. At lines 3686–3735 a player destroyed during import can discard an unused private copy. It returns false to prevent listener setup. This guard tests destruction. It does not compare two overlapping reload requests. Serialize replacements when completion order matters.

`../rive-wasm/js/src/rive.ts:3773–3788`

```ts
  this.animator.advanceIfPaused();

  // Flag ready for playback commands and clear the task queue; this order
  // is important or it may infinitely recurse
  this.readyForPlaying = true;
  this.taskQueue.process();

  this.drawFrame();

  return true;
} catch (error) {
  // Invoke LoadError for errors with loading the configured Artboard + State Machine
  const msg = resolveErrorMessage(error);
  this.eventManager.fire({ type: EventType.LoadError, data: msg });
  return Promise.reject(msg);
}
```

The task queue takes the oldest entry first. A task can contain an action and an event. Its action comes first. Suppose a paused scene queues its initial Pause notification. A Load callback calls play before readyForPlaying becomes true. The new play task waits behind Pause. The resulting Pause can therefore precede Play even though the callback has already requested play.

`../rive-wasm/js/src/rive.ts:1502–1512`

```ts
public process(): void {
  while (this.queue.length > 0) {
    const task = this.queue.shift();
    if (task?.action) {
      task.action();
    }
    if (task?.event) {
      this.eventManager.fire(task.event);
    }
  }
}
```

## Control playback and replace a scene

`../rive-wasm/js/src/rive.ts:4862–4876`

```ts
if (!this.readyForPlaying) {
  this.taskQueue.add({
    action: () => this.play(animationNames, autoplay),
  });
  return;
}
this.animator.play(names);
this.warnIfLinearAnimationNames(names, "play");
this.syncSemanticsOnStateMachines();
if (this.eventCleanup) {
  this.eventCleanup();
}
this.cleanupKeyboardInteractions();
this.setupRiveListeners();
this.startRendering();
```

The public methods below return no playback result. Query the player after a request has taken effect. A name can be one string. Arrays remain accepted with warnings. Prefer the singular machine option at startup.

| Operation | Effect and boundary |
|---|---|
| play(names?) | Queues before readiness. Starts matching instances, restores input and starts rendering. The optional second argument is forwarded on a queued retry. The ready branch starts playback regardless. |
| pause(names?) | Queues before readiness. Retains matching instances and clears pointer and keyboard hooks on this player. |
| stop(names?) | Queues before readiness. Cleans matching instances, reports removed names and clears input and semantic setup. |
| scrub(names?, value?) | Deprecated. Sets a seek on matching existing linear animations and requests drawing. The fallback value is zero. An empty list matches none. |
| reset(params?) | Replaces instances on the current file. Selects an artboard, names, autoplay and autoBind again. The two flags default to false. |
| load(params) | Validates a replacement source. Stops extended reality and playback, then starts another initialization. Returns before it finishes. |

The ready path at lines 759–834 first matches existing instances. For a new name it looks for a timeline before a machine. An unknown name here can still lead to a Play or Pause event listing current instances. This differs from initial machine selection. A named pause can even create a paused instance.

`../rive-wasm/js/src/rive.ts:765–770`

```ts
animatables = mapToStringArray(animatables);
// If animatables is empty, play or pause everything
if (animatables.length === 0) {
  this.animations.forEach((a) => (a.playing = playing));
  this.stateMachines.forEach((m) => (m.playing = playing));
} else {
```

A plain play after stop changes no instances if the lists are empty. Use a name to create one again. For a full restart supply reset with the intended machine and flags. A reset is synchronous. A bad artboard can throw after cleanupInstances already removed the old artboard. Validate names before replacement. Lines 4980–5010 do not run the complete load sequence or its final listener setup. Calling play on the intended machine restores that setup.

`../rive-wasm/js/src/rive.ts:4991–5009`

```ts
const autoplay = params?.autoplay ?? false;
const autoBind = params?.autoBind ?? false;

// Stop everything and clean up
this.cleanupInstances();

// Reinitialize an artboard instance with the state
this.initArtboard(
  artBoardName,
  animationNames,
  stateMachineNames,
  autoplay,
  autoBind,
);
// Only drain the task queue once playback commands can execute; tasks
// queued before then re-add themselves in a loop.
if (this.readyForPlaying) {
  this.taskQueue.process();
}
```

RiveResetParameters accepts artboard, stateMachine, animations, stateMachines, autoplay and autoBind. RiveLoadParameters also accepts the three sources, useOffscreenRenderer, tabIndex, semanticsMode, semanticsOptions and enableGPUCanvas. The interface declares shouldDisableRiveListeners too. The private init destructuring at lines 3272–3287 omits that field. Choose it at construction. Lines 3322–3325 retain the previous deferred choice and semantics options when omitted. They reset tabIndex and semanticsMode to their initial defaults.

```mermaid
flowchart TD
    A[Inspect instantiated timelines and machines] --> B{Any playing?}
    B -->|Yes| C[isPlaying]
    B -->|No| D{Any instances left?}
    D -->|Yes| E[isPaused]
    D -->|No| F[isStopped]
    C --> G{Settling set contains player?}
    G -->|Yes| H[isSettled can also be true]
    G -->|No| I[Not settled]
```

The state tests at lines 1039–1061 inspect both lists. A paused machine can coexist with a playing timeline. The player then reports isPlaying. Read playingAnimationNames, pausedAnimationNames, playingStateMachineNames and pausedStateMachineNames separately. Before initialization isStopped has a safe fallback. The isPlaying and isPaused getters dereference the animator directly. Wait for Load before reading them.

## Read what the player actually loaded

The source getter returns the supplied address. It can be absent for a buffer despite its string annotation. activeArtboard returns an empty string until an artboard exists. bounds returns that board's rectangle or undefined. animationNames and stateMachineNames list the available definitions on that board. A name can appear there even when its running instance does not exist.

`../rive-wasm/js/src/rive.ts:5146–5156`

```ts
public get stateMachineNames(): string[] {
  // If the file's not loaded, we got nothing to return
  if (!this.loaded || !this.artboard) {
    return [];
  }
  const stateMachineNames: string[] = [];
  for (let i = 0; i < this.artboard.stateMachineCount(); i++) {
    stateMachineNames.push(this.artboard.stateMachineByIndex(i).name);
  }
  return stateMachineNames;
}
```

The contents getter scans all artboards. Lines 5809–5847 return undefined before load and build arrays of names and inputs afterward. Each machine inspection constructs a StateMachineInstance to read input names and types. This is a discovery operation. Cache the result for that file instead of requesting it every frame. The getter itself does not explicitly delete those temporary instances.

### Choose the object to edit

A definition describes a set of values. The instance holds the current values. A binding tells the artwork which instance to use. Changing an unattached copy of a nickname cannot update the visible text.

| Task | Public calls and result |
|---|---|
| Discover the model | viewModelCount and viewModelByIndex(index) use the loaded file directly. viewModelByName(name) delegates to the file wrapper. defaultViewModel() uses the active artboard or returns null. |
| Get named choices | enums() wraps and caches the file's enumeration definitions. The class clears this cache during cleanup. Check for stale results when reusing one player for unrelated files. |
| Edit a local instance | Read viewModelInstance. bindViewModelInstance(instance) sets it and calls bind(). Passing null wakes the player but leaves the old model in place. |
| Batch assignments | setViewModelInstance(instance) installs the local instance. setGlobalViewModelInstance(name, instance) reports whether any receiver accepted it. Call bind() once after setting the group. |
| Read shared data | globalViewModelNames() falls back to an empty list. globalViewModelInstance(name) looks in the cache, then the first machine or artboard. A missing native instance yields null. |
| Resolve artwork | getArtboard(name), getBindableArtboard(name) and getDefaultBindableArtboard() delegate to RiveFile. They return null if unavailable. Bindable artboards can supply an artboard property. |

Check lines 3193–3195 and 6003–6251. The global setter checks every machine. A true result therefore says at least one machine accepted the data. It cannot establish that all accepted it. The getter can return a cached value before consulting the current artboard. Test model identity across scene swaps. For a fresh set of unrelated models, disposing the old player avoids carrying these caches across files.

`../rive-wasm/js/src/rive.ts:6105–6127`

```ts
let bound = false;
if (this.animator.stateMachines.length > 0) {
  this.animator.stateMachines.forEach((stateMachine) => {
    if (
      stateMachine.instance.setGlobalViewModelInstance(
        name,
        runtimeInstance,
      )
    ) {
      bound = true;
    }
  });
} else {
  bound = this.artboard.setGlobalViewModelInstance(name, runtimeInstance);
}
if (bound) {
  this.holdViewModelInstance(
    viewModelInstance,
    this._globalViewModelInstances.get(name),
  );
  this._globalViewModelInstances.set(name, viewModelInstance);
}
return bound;
```

`../rive-wasm/js/src/rive.ts:6063–6075`

```ts
public bind() {
  this.wake();
  if (!this.artboard || this.destroyed) {
    return;
  }
  if (this.animator.stateMachines.length > 0) {
    this.animator.stateMachines.forEach((stateMachine) =>
      stateMachine.instance.bind(),
    );
  } else {
    this.artboard.bind();
  }
}
```

### Maintain older files

A classic input belongs to a machine. A model property belongs to a data instance. Use [the binding exercise](08a-binding.md) for the supplied Lobby fields. The following accessors still exist and warn about deprecation.

* stateMachineInputs(name) returns the instantiated machine's inputs or undefined. On a StateMachineInput, inspect name and type. Set value for a number or Boolean. Call fire() for a trigger. The wrapper invokes its change hook. See lines 406–444 and 5168–5181.
* setBooleanStateAtPath(name, value, path), setNumberStateAtPath(name, value, path) and fireStateAtPath(name, path) target nested inputs. Lines 5184–5294 reject an empty name, missing board, absent input or wrong type with a warning.
* getTextRunValue(name) and getTextRunValueAtPath(name, path) read named text runs. Failed lookups yield undefined. setTextRunValue(name, value) and setTextRunValueAtPath(name, value, path) wake the player before lookup. A missing run receives no update. See lines 4779–4830 and 5297–5375.

`../rive-wasm/js/src/rive.ts:5229–5238`

```ts
const input: rc.SMIInput = this.retrieveInputAtPath(inputName, path);
if (!input) return;

if (input.type === StateMachineInputType.Boolean) {
  input.asBool().value = value;
} else {
  console.warn(
    `Input with name: '${inputName}', at path:'${path}' is not a boolean`,
  );
}
```

After a reset, reacquire inputs and model references. A deleted input wrapper clears its native pointer. Later access through that wrapper can fail even if the next scene uses the same spelling.

## Match each event with its cleanup

Use on(type, callback) to register a function. Use off(type, callback) with the same function object to remove one registration. removeAllRiveEventListeners(type?) removes the selected type or all types. The deprecated unsubscribe and unsubscribeAll methods delegate to those two removal operations. See lines 5455–5523.

| Construction callback | What reaches event.data |
|---|---|
| onLoad | Source address or the word buffer. A RiveFile Load event instead carries the file. |
| onLoadError | Failure message. |
| onPlay, onPause | Names associated with playback. A queued initial event uses the selection list. |
| onStop | Removed names. |
| onLoop | Linear animation name and loop type. A repeating animation reports a loop. A ping-pong animation waits for two turns. |
| onStateChange | Changed state names from playing machines when the list has entries. |
| onAdvance | Seconds advanced. A pointer update can send zero. |

The older onload, onloaderror, onplay, onpause, onstop, onloop and onstatechange spellings work only when the corresponding mixed-case callback is absent. See lines 3141–3164. All callbacks default to absent. Loop, StateChange and RiveEvent subscriptions produce deprecation warnings in this revision. EventType.Draw is declared but never emitted according to lines 1181–1185. AudioStatusChange is internal. A Draw listener is therefore a poor way to detect the first picture.

`../rive-wasm/js/src/rive.ts:1424–1433`

```ts
private getListeners(type: EventType): EventListener[] {
  return this.listeners.filter((e) => e.type === type);
}

// Adds a listener
public add(listener: EventListener): void {
  if (!this.listeners.includes(listener)) {
    this.listeners.push(listener);
  }
}
```

`../rive-wasm/js/src/rive.ts:1443–1451`

```ts
for (let i = 0; i < this.listeners.length; i++) {
  const currentListener = this.listeners[i];
  if (currentListener.type === listener.type) {
    if (currentListener.callback === listener.callback) {
      this.listeners.splice(i, 1);
      break;
    }
  }
}
```

`../rive-wasm/js/src/rive.ts:1470–1475`

```ts
  // Fires an event
  public fire(event: Event): void {
    const eventListeners = this.getListeners(event.type);
    eventListeners.forEach((listener) => listener.callback(event));
  }
}
```

The event manager compares listener objects when adding. The player creates a new object for each on call. Removing compares event type and callback and stops at the first match. Calling on twice with the same function can therefore produce two calls. A listener removing another listener during dispatch cannot change the filtered array already in flight.

### Run the duplicate callback experiment

From the project root, run the following with Node 26.15.1 and the pinned sibling source. Inspect the checkout before executing extracted code. The test supplies simple constructors for the two managers because Node's type stripper cannot transform constructor parameter properties. The queue, registration, selection and timing methods come from the source. Deprecation logging uses a substitute.

```sh
node --input-type=module <<'JS'
import {readFileSync} from 'node:fs'
import {stripTypeScriptTypes} from 'node:module'
import assert from 'node:assert/strict'
const src = readFileSync('../rive-wasm/js/src/rive.ts','utf8').split('\n')
const part = (a,b) => src.slice(a-1,b).join('\n')
const body = [
  'class EventManager { listeners = [];', part(1424,1475),
  'class TaskQueueManager { queue = []; constructor(m){this.eventManager=m}',
  part(1497,1513), part(2239,2273), part(7662,7670),
  'class Probe {', part(4613,4628), part(5455,5470), part(5478,5483),
  part(5506,5508), '}'
].join('\n')
const code = stripTypeScriptTypes(body)
const {EventManager, TaskQueueManager, pick, Probe} =
  Function('warnOnce','DeprecationKeys','EventType',code+
    '\nreturn {EventManager,TaskQueueManager,pick:resolveStartingPlayback,Probe}'
  )(()=>{}, {}, {})
const names = pick({stateMachine:'Café Corner', animations:'Old'})
assert.deepEqual(names.startingAnimationNames,[])
assert.deepEqual(names.startingStateMachineNames,['Café Corner'])
const p = new Probe()
p.eventManager = new EventManager()
p.durations = []
assert.equal(p.frameTime,0)
p.durations = [5,7]
assert.equal(p.frameTime,'6.0000')
const log = [], callback = () => log.push('play')
p.on('play',callback)
p.on('play',callback)
const q = new TaskQueueManager(p.eventManager)
q.add({event:{type:'play'}})
q.add({action:()=>p.off('play',callback),event:{type:'play'}})
q.process()
p.removeAllRiveEventListeners('play')
p.eventManager.fire({type:'play'})
assert.deepEqual(log,['play','play','play'])
console.log(names, p.fps, p.frameTime, log)
JS
```

Predict two callbacks for the first event. The next task removes one before delivering its event. The total is three. Clearing the type leaves zero for the final dispatch. Replace the second registration with a comment. The final assertion now reports one callback. Restore the test and repeat. In an application, register once when the screen opens and remove it when the screen closes.

## Keep browser input separate from player notifications

setupRiveListeners(options?) rebuilds pointer and keyboard hooks and ensures controller handling. The optional isTouchScrollEnabled setting overrides the player's field for this setup. The pointer list comes from playing machines with listeners. Keyboard setup uses the first playing machine with focus nodes. It needs an ordinary page canvas. clearFocus() requests focus removal on every playing machine with focus nodes. See lines 3454–3539 and 6258–6261.

`../rive-wasm/js/src/rive.ts:3635–3641`

```ts
public removeRiveListeners(): void {
  if (this.eventCleanup) {
    this.eventCleanup();
    this.eventCleanup = null;
  }
  this.cleanupKeyboardInteractions();
}
```

removeRiveListeners() clears pointer and keyboard hooks. It does not remove callbacks registered with on. It also leaves controller disposal to cleanupInstances. This distinction matters when closing a menu over a live match. Merely removing browser listeners cannot silence a score callback.

enableSemantics() wakes the player and enables an accessible description of the controls. semanticTree and accessibilityOverlay expose the current objects or null. For headset use, choose xr at construction. xrMode(mode?) returns a promise for an available mode or null. enterXR(mode?) requires a loaded compatible player and can reject. Read inXR for current state and call exitXR() to request exit. See lines 3218–3238, 5118–5128, 5623–5671 and 5731–5744. [The device chapter](08b-devices.md) follows the browser interactions.

## Resize without moving the buttons

Suppose a canvas takes 640 by 360 units of page space. At a display ratio of two, its drawing surface needs 1280 by 720 pixels. Doubling each side multiplies total pixels by four. This can improve detail while increasing the amount of drawing.

`../rive-wasm/js/src/rive.ts:5083–5102`

```ts
public resizeDrawingSurfaceToCanvas(customDevicePixelRatio?: number) {
  if (this.canvas instanceof HTMLCanvasElement && !!window) {
    const { width, height } = this.canvas.getBoundingClientRect();
    const dpr = customDevicePixelRatio || window.devicePixelRatio || 1;
    this.canvas.width = dpr * width;
    this.canvas.height = dpr * height;
    // After sizing, so the scale it reports reads the canvas's new size.
    this.devicePixelRatioUsed = dpr;
    this._needsRedraw = true;
    this.resizeToCanvas();

    if (this.layout.fit === Fit.Layout && this.artboard) {
      const scaleFactor = this._layout.layoutScaleFactor;
      this.artboard.width = width / scaleFactor;
      this.artboard.height = height / scaleFactor;
    }

    this.drawFrame();
  }
}
```

resizeDrawingSurfaceToCanvas(ratio?) measures a page canvas, selects a ratio, sets backing dimensions and requests a draw. A supplied zero falls through to the window value or one. The method skips an offscreen canvas. resizeToCanvas() alone updates the layout rectangle from existing backing dimensions. It leaves the backing store alone. Setting layout also wakes the player. A missing or zero maximum dimension invokes resizeToCanvas. See lines 5035–5069.

devicePixelRatioUsed reports the scale used for display. Writing it marks the accessible transform dirty when the scale changes and reports display scale. It does not resize the pixel buffer. With Fit.Layout, a scale factor of two gives an artboard of 320 by 180 in this example. That calculation uses page size. Read and set artboardWidth and artboardHeight to control the logical size. resetArtboardSize() restores the active board or clears pending overrides. See lines 5874–5943.

The volume field starts at one. The setter multiplies its value by systemVolume. Lines 1627–1634 return zero when audio is unavailable. Reading volume can copy the resulting artboard value into the cached value. Keep the user's requested level separately when diagnosing mute behavior. Scripted playback has a separate gain path in [the audio chapter](24a-sound.md).

`../rive-wasm/js/src/rive.ts:5853–5865`

```ts
public get volume(): number {
  if (this.artboard && this.artboard.volume !== this._volume) {
    this._volume = this.artboard.volume;
  }
  return this._volume;
}

public set volume(value: number) {
  this._volume = value;
  if (this.artboard) {
    this.artboard.volume = value * audioManager.systemVolume;
  }
}
```

The inkbleed switch selects an edge smoothing method. Construction must opt in. Lines 5952–5986 disable the capability when the renderer refuses. The warning names WebGL 2, but the WebGPU implementation also supports this switch. Check `../rive-wasm/wasm/js/webgpu_renderer.js:295–296` and `../rive-wasm/wasm/src/bindings_webgpu.cpp:1039–1054`. Treat the actual renderer result as the deciding evidence.

## Decide whether to keep drawing

drawFrame() removes the instance from the settled set and increments its wake counter. During extended reality the headset controls timing. On a page with an active document timeline, a loaded board without a pending frame can draw with null time. The runtime resolves that frame immediately. Without a usable timeline value it schedules work.

`../rive-wasm/js/src/rive.ts:4042–4060`

```ts
public drawFrame() {
  // A settled instance resumes its loop from this frame, and a frame that
  // called this from a callback doesn't settle.
  this.removeFromSettledInstances();
  this._wakeGeneration++;
  // The session's own callback draws its frames, and nothing may be drawn
  // into them between two.
  if (this.inXR) {
    return;
  }
  if (document?.timeline?.currentTime) {
    if (this.loaded && this.artboard && !this.frameRequestId) {
      this.draw(null);
      this.runtime?.resolveAnimationFrame();
    }
  } else {
    this.scheduleRendering();
  }
}
```

stopRendering() sets an explicit stop flag and cancels a pending request if loaded. startRendering() clears that flag and calls drawFrame. Neither operation deletes a machine or changes its playing flag. isSettled reports a different condition. The player is still playing but has entered the settled set. A direct canvas change that bypasses the player can need a drawFrame call. See lines 5533–5561 and [the frame loop](07-frame.md).

### Interpret the timing counters

enableFPSCounter(callback?) and disableFPSCounter() forward to the shared runtime. They control a frames per second counter. The individual player also exposes three profiling fields marked internal in the TypeScript source. Lines 4551–4566 append callback end times to frameTimes and elapsed processing time to durations. The arrays retain a rolling second. frameCount increments on this path even if the draw condition skipped a picture. Treat these fields as diagnostic observations.

`../rive-wasm/js/src/rive.ts:4613–4628`

```ts
public get fps() {
  return this.durations.length;
}

/**
 * The average time to draw a frame over the last second, in milliseconds.
 * A string with 4 decimal places, or `0` before any frame is drawn.
 */
public get frameTime() {
  if (this.durations.length === 0) {
    return 0;
  }
  return (
    this.durations.reduce((a, b) => a + b, 0) / this.durations.length
  ).toFixed(4);
}
```

The fps getter counts retained samples. The frameTime getter returns numeric zero without samples. Otherwise it returns a string rounded to four decimal places. The experiment above supplies two durations, five and seven milliseconds. Their mean is (5 + 7) / 2 = 6. The exact result is the string `"6.0000"`. Convert it with Number before arithmetic. A sample count of two here describes the supplied array. It measures neither screen refresh nor graphics hardware time.

## Recover after a graphics context disappears

A graphics context owns the resources used to draw. Restoring a context can require another import. Lines 3894–3922 make this decision. A caller-supplied file may still be available. A private copy created during fallback can lack both a source address and a retained player buffer. In that case the code stops scheduling and warns once.

`../rive-wasm/js/src/rive.ts:3898–3908`

```ts
const riveFile = this.ownsRiveFile ? undefined : this.riveFile;
if (!this.src && !this.buffer && !riveFile) {
  this.stopRendering();
  if (!Rive.replayContextLostWarned) {
    Rive.replayContextLostWarned = true;
    console.warn(
      "Rive: the replay worker's WebGL context was restored, but this instance has no `src` or `buffer` to reload from, so its canvas stays blank.",
    );
  }
  return;
}
```

If a source remains, the reload passes both playing and paused names into one request. All receive the same autoplay value. Suppose a timeline was playing and a machine was paused. The combined isPlaying value is true. The reload can start both. It also infers autoBind from the presence of a local instance. That cannot reconstruct every manually selected profile. Save the intended playback state and application data outside the renderer. After Load, confirm the lists and restore the intended bindings. This is a source prediction. The exercises do not induce physical device loss.

`../rive-wasm/js/src/rive.ts:3909–3921`

```ts
this.load({
  src: this.src,
  buffer: this.buffer,
  riveFile,
  artboard: this.activeArtboard,
  animations: this.playingAnimationNames.concat(this.pausedAnimationNames),
  stateMachines: this.playingStateMachineNames.concat(
    this.pausedStateMachineNames,
  ),
  autoplay: this.isPlaying,
  autoBind: this._viewModelInstance !== null,
  enableGPUCanvas: this.deferredRenderer,
});
```

## Release resources in dependency order

First disconnect application callbacks. A player can keep an event manager even after it releases its renderer. A file listener and a player listener also belong to different objects. Remove each registration from its owner.

cleanupInstances() clears input hooks, controller state and accessibility state. It stops the animator and deletes the active artboard. The file and renderer can remain available. deleteRiveRenderer() stops extended reality, detaches the rendering session and deletes the renderer. Neither method alone performs full teardown.

`../rive-wasm/js/src/rive.ts:4755–4771`

```ts
public cleanupInstances() {
  if (this.eventCleanup !== null) {
    this.eventCleanup();
  }
  this.cleanupKeyboardInteractions();
  this.cleanupGamepadInteractions();
  // Tear down semantics before deleting state machines — the overlay's action
  // closures point at instances that stop() is about to free.
  this.cleanupSemantics();
  // Delete all animation and state machine instances synchronously via the
  // animator
  this.animator?.stop();
  if (this.artboard) {
    this.artboard.delete();
    this.artboard = null;
  }
}
```

Use cleanup() when retiring the player. Lines 4636–4682 mark it destroyed, leave the settled set and stop scheduling. Binding the graphics context before deleting objects makes the right context available to their cleanup routines. The code removes its resize observation before releasing the file. Detaching the session first prevents the renderer from continuing to use file resources.

`../rive-wasm/js/src/rive.ts:4661–4666`

```ts
if (this.renderer) {
  this.renderer.detachSession?.();
}
this.releaseCurrentRiveFile(/* isTeardown */ true);
this.riveFile = null;
this.deleteRiveRenderer();
```

`../rive-wasm/js/src/rive.ts:4675–4682`

```ts
  this.releaseViewModelInstance(this._viewModelInstance);
  this._viewModelInstance = null;
  this._globalViewModelInstances.forEach((instance) =>
    this.releaseViewModelInstance(instance),
  );
  this._globalViewModelInstances.clear();
  this._dataEnums = null;
}
```

The code also disconnects audio and page visibility handlers. A reference count matters when two viewers share one file. Do not independently clean that shared file while either viewer still draws. A destroyed player has no supported restart path here. Create a new player for the next screen.

If startup fails, record the exact LoadError data. Confirm the source, inspect the artboard and machine names, and check renderer capability in that order. A missing machine can have fallen back to an animation. Test the actual playing list before investigating keyboard focus. During a deployed graphics failure, the [browser startup trace](06-web-host.md) separates the device, file import and embedded program.

## Audit the public names against this checkout

The class also offers the static suppressDeprecationWarnings property. Its getter returns a frozen copy of the shared warning identifiers. The setter replaces the shared suppression list at lines 2903–2909. Suppressing a warning cannot restore removed behavior. Track legacy uses before changing this shared setting.

Run this index check from the project root. It compares literal names in the prose against explicit public declarations and constructor parameters. It counts each distinct name once. For example, a getter and setter for volume represent one name. The constructor itself has no public keyword. The four fields marked internal or exposed directly are included where declared public.

```sh
python3 - <<'PY'
from pathlib import Path
import re
src = Path('../rive-wasm/js/src/rive.ts').read_text().splitlines()
doc = Path('src.Rive/bicycle-kicks-remake/markdown/28-browser-contracts.md').read_text()
player = '\n'.join(src[2792:6263])
api = set(re.findall(
    r'^  public (?:static )?(?:async )?(?:get |set )?(\w+)', player, re.M))
params = set(re.findall(
    r'^  (\w+)\??:', '\n'.join(src[1735:2032]), re.M))
prose = re.sub(r'\x60\x60\x60[\s\S]*?\x60\x60\x60', '', doc)
for label, names in [('public', api), ('parameters', params)]:
    missing = sorted(n for n in names if not re.search(r'\b'+n+r'\b', prose))
    print(label, len(names), 'missing', missing)
    assert not missing
PY
```

A missing name identifies a gap or a changed source revision. The check does not prove the explanation correct. It cannot detect a changed default or fallback order. Recheck those branch bodies after upgrades. The Node experiment exercises selected methods with controlled data. It never opens a browser, creates a device or starts the original game. The native offline player uses a separate [runtime host](02-runtime.md).
