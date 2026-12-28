# Give two players their own copy of a scene

Imagine two children with copies of the same coloring page. One colors the ball red. The other leaves it white. Rive calls the original drawing an **artboard**. Each live copy is an **artboard instance**. The copies can use the same instructions for moving the ball. Each player needs a separate clock to show a different moment.

Use [the file lifetime chapter](06a-lifetime.md) to reach an imported file. This chapter follows the native C++ runtime from that file to a live drawing. Paths start at the sibling `rive-runtime` checkout. The record examples come from the supplied export in `build/inventory.txt`, separate from the editable Sunbreak Park project.

## Choose what to open

Number the artboards from zero. The file records at lines 140–174, 208–224, 225–264 and 265–308 predict these choices for a successful decode.

| Index | Name | Width × height | Result of asking the instance for its default scene |
|---:|---|---:|---|
| 0 | Bicycle Kicks | 1280 × 720 | State machine Café Corner, selected by index 0 |
| 1 | Home modes | 1160 × 76 | Animation Stack |
| 2 | Impact poses | 760 × 370 | Animation Strike |
| 3 | Pass pennant | 256 × 144 | Animation Relay |

A state machine chooses what happens next from its current state and inputs. An animation reads a timeline. A `Scene` gives the caller a common way to advance and draw either one. These choices describe what the runtime would select. The game script can make its own choice.

Read the return type before choosing a function. In C++, `T*` here means a borrowed pointer to an object of type T. The owner must stay alive. A `std::unique_ptr<T>` owns one object and releases it when the pointer goes out of scope. A null pointer, written `nullptr`, means there is no object. A trailing `const` allows the call through a read-only reference. The runtime can still fill a cache.

| Request on `File` | Result | Missing case |
|---|---|---|
| `size_t artboardCount() const` | Number of artboards | Zero for an empty list |
| `const Artboard* artboardHeader(size_t index) const` | Borrow the record without forcing its body to load | Null |
| `std::string artboardNameAt(size_t index) const` | Copy the name from the record | Empty string |
| `artboard()`, `artboard(size_t index)`, `artboard(std::string name)` | Borrow an `Artboard*` after decoding, by first position, index or exact name | Null |
| `artboardDefault()`, `artboardAt(size_t index)`, `artboardNamed(std::string name)` | Own a `std::unique_ptr<ArtboardInstance>` | Null on missing source or failed clone |

See `include/rive/file.hpp:319–344,385–393` and `src/file.cpp:2196–2259,2313–2368`. Names are case sensitive. The first match wins. Index 4 is outside this file. The default artboard is always the first one in this lookup.

```cpp
std::string File::artboardNameAt(size_t index) const
{
  auto ab = artboardHeader(index);
  return ab ? ab->name() : "";
}
```

Read the last line as a question. If there is a record, follow the pointer with `->` and ask for its name. Otherwise return an empty string. Use the count to distinguish an unnamed entry from an invalid index.

## Check the drawing even when the pointer exists

An artboard header can survive damage to its body. The header carries the name, size and references to the default machine and view model. The body contains objects, animations and machines.

`FileImportOptions::deferDecoding` defaults to false in `include/rive/file.hpp:86–110`. When enabled, eligible bodies wait until use. The first artboard still loads at import in a normal build. A timeline's key data can wait separately. Use `hasDeferredBody()` to check whether a body is waiting. Use `decoded()` to obtain the usable source before reading its objects.

In `src/artboard.cpp:2420–2491`, `ensureDecoded()` asks the file to read a waiting body. The returned source can differ from the original header.

```cpp
const Artboard* Artboard::decoded() const
{
  ensureDecoded();
  // Once decoded nothing changes it (a failed decode set it before
  // publishing the body as null), so it reads without the lock.
  const ArtboardSourceState* state = m_sourceState.get();
  return state != nullptr && state->deferral.standIn != nullptr
             ? state->deferral.standIn
             : this;
}
```

In `src/file.cpp:1558–1662`, a failed read before resolution lets the file discard the body and initialize an empty one. A failure during resolution can leave objects connected. The file keeps those objects for cleanup. It supplies an empty replacement through `makeEmptyStandIn()`. Both failures set a flag. Check `failedToDecode()` on the instance you plan to use. A healthy parent can contain a failed child.

The test in `tests/unit_tests/runtime/lazy_artboard_test.cpp:485–523` describes a failed child. The child still contains one object because slot zero holds the artboard itself.

```cpp
CHECK(nested->objects().size() == 1);
CHECK(lazy->deferredArtboardStats().decodeFailures == 1);
CHECK(lazy->artboardHeader(1)->failedToDecode());
// Instances report the failure of what they were made from.
CHECK(nested->failedToDecode());
CHECK_FALSE(host->failedToDecode());
```

## Trace one copy from the file to its first update

A file creates a fresh set of objects for each live copy. The copy keeps the original object numbers. This is why one shared timeline can address the correct letter on either copy.

```mermaid
flowchart TD
    A[File request by name or index] --> B{Source exists?}
    B -->|No| N[Return null]
    B -->|Yes| C[Decode if needed and select source or replacement]
    C --> D[Copy properties and assign source]
    D --> E[Clone slots and retarget data bindings]
    E --> F[Attach data context and initialize]
    F --> G{Initialization succeeds?}
    G -->|No| N
    G -->|Yes| H[Retain file and build focus tree]
    H --> I[Check for optional watermark]
    I --> J[Return live instance]
    J --> K{Body failed to decode?}
    K -->|Yes| L[Caller handles empty drawing]
    K -->|No| M[Caller can select a scene]
```

### Preserve object numbers

During import, `ArtboardImporter::resolve` in `src/importers/artboard_importer.cpp:40–53` validates the source before initialization. Unknown records can occupy empty slots. Validation removes parent loops and objects that depend on invalid parents. It repeats until the surviving list stops changing. See `src/artboard.cpp:341–468`. Rejected objects stay allocated until destruction because other import records may still refer to them.

```cpp
StatusCode ArtboardImporter::resolve()
{
  if (!m_Artboard->validateObjects())
  {
    return StatusCode::InvalidObject;
  }
  return m_Artboard->initialize();
}
```

This version of `validateObjects()` returns true after cleaning up. The false branch above is a guard. The runtime can still reject the artboard in `initialize()`.

The live copy uses the template in `include/rive/artboard.hpp:1384–1469`. The default type is `ArtboardInstance`. The optional factory supplies resources such as drawing buffers. A null override keeps the existing factory.

```cpp
template <typename T = ArtboardInstance>
std::unique_ptr<T> instance(Factory* factory = nullptr) const
```

The generated `copy` in `include/rive/generated/artboard_base.hpp:88–98` transfers the two origin fractions and the default machine and view model identifiers. It delegates inherited properties to `LayoutComponent::copy`. The template also copies the frame-origin setting and original dimensions. An instance made from another instance continues to consult the same source for animation definitions.

```cpp
artboardClone->m_artboardSource = isInstance() ? m_artboardSource : this;
artboardClone->reserveListsLike(*this);
DataBindsByTarget dataBindsByTarget;
sortDataBindsByTarget(dataBindsByTarget);
```

The clone puts itself in slot zero. For later slots it keeps each hole. If slot 7 is empty, the P range at slot 8 still receives its animation. Removing slot 7 would shift every later target.

```cpp
cloneObjects.push_back(object == nullptr ? nullptr : object->clone());
```

A data binding connects a value to an object. `sortDataBindsByTarget` and `cloneObjectDataBinds` in `src/artboard.cpp:2168–2225` scan up to eight bindings directly. With more, they sort pairs of target and original index. A lower-bound search finds the first matching target. Each copy uses `cloneWithTarget` to point at the new object. The clone gets its data context only after all bindings exist. Earlier assignment could apply values while construction was incomplete.

A different factory triggers `reinstanceNestedArtboards` before initialization. It replaces eligible mounted children only when the new instance succeeds. See `src/artboard.cpp:470–492`. Direct calls to `instance()` do not perform the file wrapper's ownership and focus setup.

### Resolve references before using them

In `src/artboard.cpp:494–836`, `initialize()` starts with a layout at (0, 0) using the current width and height. The first pass calls `onAddedDirty` to find direct references such as a parent. The second calls `onAddedClean` after those links exist. A child can then follow a parent to its own parent. Both passes skip empty object slots. Only the source initializes the shared animation and machine definitions.

`include/rive/status_code.hpp` defines four results in order. `Ok` is 0, `MissingObject` is 1, `InvalidObject` is 2 and `FailedInversion` is 3. The gate in `src/artboard.cpp:335–339` stops these passes only for an invalid object.

```cpp
static bool canContinue(StatusCode code)
{
  // We currently only cease loading on invalid object.
  return code != StatusCode::InvalidObject;
}
```

Initialization collects hosts, drawables and masks. It builds dependencies and inserts drawing helpers for layouts that need them. A dependency tells the runtime which component must update first. `sortDependencies` in `src/artboard.cpp:1630–1660` tries to reuse the source order. A mismatch triggers a new sort. The method assigns positions in the order and marks the components for update.

```cpp
bool replayed = replaySourceDependencyOrder(m_artboardSource);

if (!replayed)
{
  DependencySorter sorter;
  sorter.sort(this, m_DependencyOrder);
}
```

After draw rules, `initScriptedObjects` initializes eligible scripts on instances and fills their inputs. See `src/artboard.cpp:1810–1825`. The template rejects a failed initialization.

```cpp
if (artboardClone->initialize() != StatusCode::Ok)
{
  return nullptr;
}
```

### Keep the owners alive

`File::instanceArtboard` in `src/file.cpp:2232–2260` installs the Luau scripting environment when enabled. It also stores a counted reference to the file and sets up a focus manager. Focus selects the control that receives keyboard input. Mounted children can share the root manager.

```cpp
artboardInstance->file(ref_rcp(this));
```

The public `void file(rcp<const File> file)` stores this reference. The getter `rcp<const File> file() const` returns it. A counted reference keeps the file alive until the last holder releases it. Keep the file alive yourself when using a direct clone that borrows its source.

The three top-level file calls also run `attachWatermark` in `src/file.cpp:2270–2311`. An enabled manifest selects a separate artboard. The file skips a missing source, the watermark itself or a failed copy. The watermark needs a default or first state machine. An animation alone cannot drive it. Embedded artboards and the named and default bindable wrappers use the inner instance path for hosted content.

## Choose a scene without guessing

A definition says what can play. A live player holds the current time or state. An artboard can have several definitions. Each successful player request creates a new player tied to that artboard instance.

The lookup code lives in `include/rive/artboard.hpp:882–897,1347–1384,1692–1735` and `src/artboard.cpp:5159–5164,5717–5778,6359–6424`.

| Operation | Animation | State machine |
|---|---|---|
| Count as `size_t` | `animationCount()` | `stateMachineCount()` |
| Copy a name at a zero-based `size_t` index | `animationNameAt(index)` | `stateMachineNameAt(index)` |
| Borrow a definition by index or exact name | `animation(index)`, `animation(name)` | `stateMachine(index)`, `stateMachine(name)` |
| Borrow entry zero | `firstAnimation()` | `firstStateMachine()` |
| Own a player on `ArtboardInstance` | `animationAt(index)`, `animationNamed(name)` | `stateMachineAt(index)`, `stateMachineNamed(name)` |

The definition types are `LinearAnimation*` and `StateMachine*`. Lookups take a `size_t` or a `const std::string&`. Name lookups stop at the first match. Missing objects return null. Invalid name indices return an empty string. A machine player inherits an existing data context. Creating another player does not duplicate the target drawing.

```cpp
std::unique_ptr<LinearAnimationInstance> ArtboardInstance::animationAt(
    size_t index)
{
  auto la = this->animation(index);
  return la ? std::make_unique<LinearAnimationInstance>(la, this) : nullptr;
}
```

```cpp
auto smInstance = std::make_unique<StateMachineInstance>(sm, this);
if (auto dc = dataContext())
{
  smInstance->inheritDataContext(dc);
}
return smInstance;
```

`int defaultStateMachineIndex() const` checks the stored index against the source list. An absent or invalid selection gives −1. `defaultStateMachine()` returns an empty owning pointer for that case. Only `defaultScene()` makes the following additional attempts.

```mermaid
flowchart TD
    A[Request default scene] --> B{Valid selected machine?}
    B -->|Yes| C[Create selected machine player]
    B -->|No| D{Machine at index zero?}
    D -->|Yes| E[Create first machine player]
    D -->|No| F{Animation at index zero?}
    F -->|Yes| G[Create first animation player]
    F -->|No| H[Return null]
```

```cpp
std::unique_ptr<Scene> ArtboardInstance::defaultScene()
{
  std::unique_ptr<Scene> scene = this->defaultStateMachine();
  if (!scene)
  {
    scene = this->stateMachineAt(0);
  }
  if (!scene)
  {
    scene = this->animationAt(0);
  }
  return scene;
}
```

> **Key insight.** A successful scene lookup cannot prove that the artist authored a state machine. A source with neither kind of motion gains a machine during initialization. Even an empty replacement can pass this test. Check the decode flag and expected content separately.

This branch in `src/artboard.cpp:548–556` explains why the last exit in the diagram is uncommon. Pass pennant already contains Relay, so this branch skips it.

```cpp
if (ownAnimations().empty() && ownStateMachines().empty())
{
  auto sm = new StateMachine();
  sm->name("Auto Generated State Machine");
  m_sourceState.ensureAllocated()->stateMachines.push_back(sm);
}
```

In `tests/unit_tests/runtime/default_state_machine_test.cpp:13–32`, the fixture `entry.riv` names its selected machine State Machine 1. The test compares the two player names. Matching names do not imply shared playback state.

```cpp
auto scene = abi->defaultScene();
REQUIRE(scene != nullptr);
REQUIRE(scene->name() == smi->name());
```

## Find a letter in the right copy

Object numbers, positions in a filtered list and paths answer different questions. In Pass pennant the text run named Pass occupies slot 6. It is the first text run, so its index among text runs is zero. Its text is PASS. See inventory lines 265–272.

| Local request | What it counts or returns | Failure |
|---|---|---|
| `objects()` on a decoded artboard | The full object vector including empty slots | Check each pointer |
| `Core* resolve(Id id) const` | Runtime slot, including 0 for the artboard | Null for empty or out-of-range slots |
| `int objectIndex(Core* component) const` | First slot with the same pointer | −1 |
| `uint32_t idOf(Core* object) const` | First slot with the same pointer | 0, also a valid artboard slot |
| `count<T>()`, `objectAt<T>(index)` | Number of matches and borrowed pointer at that filtered position | Zero or null |
| `find<T>(name)`, `find<T>()` | First matching pointer or a vector of all matching pointers | Null or empty vector |

Use a non-null pointer for the reverse lookup. A null pointer could match a hole. The template letter T specifies the type to match. The search defaults to `Component`. The runtime implementation is in `include/rive/artboard.hpp:1270–1345` and `src/artboard.cpp:1961–2003`. Editor builds treat an empty identifier specially and can consult a separate resolver.

```cpp
if (object != nullptr && object->is<T>() &&
    object->as<T>()->name() == name)
{
  return static_cast<T*>(object);
}
```

A local search stops at this artboard's own list. A nested artboard is a host component with a place for another live artboard. A path names the hosts to visit in order. The supplied game instead lists three `ScriptInputArtboard` records at lines 147–149. They give no evidence of a nested host named `passRig`. For that export, open Pass pennant directly and search locally for Pass.

### Walk two levels in a tested file

Use the runtime fixture `runtime_nested_text_runs.riv` for a real nested example. In `tests/unit_tests/runtime/nested_text_run_test.cpp:13–70`, the first argument names the text run. The second names the route from ArtboardA.

```cpp
auto textRunB1C1 = artboard->getTextRun(
    "ArtboardCRun",
    "ArtboardB-1/ArtboardC-1");
REQUIRE(textRunB1C1->is<rive::TextValueRun>());
REQUIRE(textRunB1C1->text() == "Artboard C Run");
```

1. `nestedArtboardAtPath` splits at the first slash. `nestedArtboard("ArtboardB-1")` finds the first matching host and calls `mountDeferred()`.
2. Follow the host's `artboardInstance()` to the live B copy. Search that copy for ArtboardC-1.
3. The last segment returns a `NestedArtboard*`. `getTextRun` checks its mounted child and calls `find<TextValueRun>` there.
4. The test also opens ArtboardC-2. The two text runs can now hold different strings.

```cpp
REQUIRE(textRunB1C1->text() == "Artboard B1C1 Run Updated");
REQUIRE(textRunB1C2->text() == "Artboard B1C2 Run Updated");
```

The path code in `src/artboard.cpp:5779–5824,6472–6493` rejects an empty first segment. A leading slash or doubled internal slash fails. A single trailing slash leaves no remaining path and returns the host. Names must match exactly.

There is a further failure to watch for. A host can exist with no mounted child. The recursive branch assumes the intermediate child exists.

```cpp
auto artboard = nested->artboardInstance();
return artboard->nestedArtboardAtPath(restOfPath);
```

For optional children, walk one name at a time. Check the host and then its child before continuing. A missing final child makes `getTextRun` return null. A missing intermediate child can cause a null dereference in the recursive branch.

`NestedArtboard::cloneReferencesInto` in `src/nested_artboard.cpp:99–146` can defer a collapsed host when the file allows it. A name lookup can therefore create a child even while hidden. At lines 1804–1838, `mountDeferred` clears the deferred flag first. Missing source, missing host or failed instance creation leaves the slot empty. A successful child takes the host's factory and volume. Its nested animations then initialize.

### Read an input safely

A state machine input can be a switch, a number or a one-time trigger. The prefix SMI means state machine instance. On `ArtboardInstance`, these methods take `const std::string& name` followed by `const std::string& path`. All returned pointers are borrowed. Look them up again after replacing a child.

| Method | Return | Use |
|---|---|---|
| `input(name, path)` | `SMIInput*` | Find an input before checking its type |
| `getBool(name, path)` | `SMIBool*` | Known true or false input |
| `getNumber(name, path)` | `SMINumber*` | Known numeric input |
| `getTrigger(name, path)` | `SMITrigger*` | Known trigger |
| `getTextRun(name, path)` | `TextValueRun*` | Text on the mounted drawing |

An empty path returns null. For a root machine, use its own one-argument getters. They check type and name in `src/animation/state_machine_instance.cpp:7332–7360`. For a child, `NestedArtboard::input` checks nested machines in order. The overload with a machine name restricts that search. See `src/nested_artboard.cpp:1053–1087`.

The shared `getNamedInput<InstType>` helper in `src/artboard.cpp:6425–6470` checks presence but assumes the requested type matches. A wrong typed request can produce an invalid cast.

```cpp
if (input != nullptr && input->input() != nullptr)
{
  return static_cast<InstType*>(input->input());
}
```

When the type is uncertain, pass the generic result to `SMINumber::from`, `SMIBool::from` or `SMITrigger::from`. Check for null. Their helper in `src/animation/state_machine_input_instance.cpp:17–39` checks the type before casting.

```cpp
return input != nullptr && input->inputCoreType() == Input::typeKey
           ? static_cast<Instance*>(input)
           : nullptr;
```

In `tests/unit_tests/runtime/nested_input_test.cpp:48–82`, CircleOuterNumber starts at zero. Writing 10 through the typed pointer changes the number visible through the nested wrapper. Writing 99 through the wrapper changes the same input.

## Decide which values to share

A data context groups the values that bindings read. For two scoreboards showing the same score, share the score data. To give each player a separate score, bind separate view model instances. A view model instance holds live values matching the fields the designer defined.

| Call | Effect in `src/artboard.cpp:5902–6014,6160–6292` |
|---|---|
| `dataContext()` | Read the counted context pointer |
| `setViewModelInstance(value)` | Install the main value. Null does nothing |
| `bind()` | Apply an existing context. Does nothing without one |
| `bindViewModelInstance(value, parent)` | Set the main value, optionally attach a parent and bind. Null unbinds |
| `bindViewModelInstances(values, parent)` | Replace the context using a vector of instances. An empty vector unbinds |
| `setGlobalViewModelInstance(name, value)` | Select a global slot by name. Null clears it. Call `bind()` to apply |
| `globalViewModelInstance(name)` | Read the current slot without creating a value |
| `unbind()` | Clear the context and disconnect bindings here and below |

The global setter returns false without a backing file, for an unknown name or for a non-global slot. The implementation checks the slot's model. It accepts an override from a different model. Clearing a valid slot without a context returns true.

`internalDataContext` installs the parent context before visiting hosts. A host with a matching model receives that value and its parent context. Others inherit the context. The method binds and sorts local bindings, then passes data to consumers and scripts. See [binding](08a-binding.md) for the value path.

## Measure the frame before placing a pointer

The frame is the rectangle allocated to the drawing. The origin is the point the artist chose as coordinate (0, 0). A fraction of 0.5 means halfway across a dimension. Try a 256 by 144 frame with both fractions set to 0.5. This example changes the authored defaults of zero.

`bounds()` returns an axis-aligned bounding box, abbreviated AABB. Its edges stay parallel to the coordinate axes. The code in `src/artboard.cpp:5077–5094` uses left, top, width and height for `fromLTWH`.

```cpp
AABB Artboard::bounds() const
{
  return m_FrameOrigin ? AABB(0.0f, 0.0f, layoutWidth(), layoutHeight())
                       : AABB::fromLTWH(
                             -layoutWidth() * originX(),
                             -layoutHeight() * originY(),
                             layoutWidth(),
                             layoutHeight());
}
```

| Setting | Top left | Bottom right | What happens during drawing |
|---|---|---|---|
| `frameOrigin(true)`, the default | (0, 0) | (256, 144) | Translate content by (128, 72) |
| `frameOrigin(false)` | (−128, −72) | (128, 72) | Leave the content origin in place |

`origin()` gives the local top left in these examples. `worldBounds()` uses the node position and stored layout dimensions. It does not measure every rotated or overflowing pixel. `Scene::bounds()` starts at (0, 0) and uses the instance width and height. See `include/rive/scene.hpp:30–40` and `src/scene.cpp:7–17`.

With `WITH_RIVE_LAYOUT`, `layoutWidth()`, `layoutHeight()`, `layoutX()` and `layoutY()` read the computed layout. Otherwise the first two read width and height and the offsets return zero. `resetSize()` writes `originalWidth()` and `originalHeight()` back to the size properties. See `src/artboard.cpp:2668–2702` and `include/rive/artboard.hpp:1208–1233`.

For a hit test, convert the point to the right space. `rootToLocal` at `src/artboard.cpp:3505–3521` maps the origin and two unit steps to reconstruct the transform. It then tries to undo that transform. Supply a valid output pointer. If the transform flattens an axis, there may be no unique answer.

```cpp
if (!toRoot.invert(&toLocal))
{
  return false;
}
*outLocal = toLocal * rootPosition;
return true;
```

## Advance, draw and release in order

Call `Scene::advanceAndApply(float elapsedSeconds)` once per time step for the chosen player. One sixtieth of a second advances Relay by one authored frame at normal speed. The player already advances its target. An extra artboard advance can move nested work twice.

- `LinearAnimationInstance::advanceAndApply` polls pending work, advances the clock, applies the pose and advances the drawing. See `src/animation/linear_animation_instance.cpp:279–293`.
- `StateMachineInstance::advanceAndApply` polls first. During an active watermark it settles the main drawing at time zero. Pending script work can keep the return value true while the scene is still. See `src/animation/state_machine_instance.cpp:7025–7064`.
- For a drawing without a selected player, `Artboard::advance` polls, adds the root flag, advances components and timed bindings, then runs an update pass. See `src/artboard.cpp:3344–3430`.

```cpp
AdvanceFlags advancingFlags = flags;
advancingFlags |= AdvanceFlags::IsRoot;
bool didUpdate = advanceInternal(elapsedSeconds, advancingFlags);
if (updatePass(true))
{
  didUpdate = true;
}
return didUpdate || hasDirt(ComponentDirt::Components);
```

The vertical bar combines independent flags. In `include/rive/advance_flags.hpp`, None is 0, AdvanceNested is 1, Animate is 2, IsRoot is 4 and NewFrame is 8. The defaults in `include/rive/artboard.hpp:991–998` combine 1, 2 and 8. The root call adds 4 for a total of 15.

`updatePass` updates bindings and styles, then schedules joystick work around component updates. A dirty component needs recalculation. `updateComponents` walks marked slots in dependency order. It can repeat up to 100 times per call. Collapsed components wait until visible. A later change can require another pass. See `src/artboard.cpp:2889–2974` and [the frame loop](07-frame.md).

`Scene::draw` delegates to the instance. `Artboard::draw` increments the thread's frame counter. It draws an active watermark or calls `drawContent`. That method clears the change flag, translates the frame origin if enabled, applies rotation and scale, then clips if requested. See `src/artboard.cpp:3591–3610,3768–3825`.

A host can use `didChange()` to decide whether to redraw a retained picture. `skipDraw()` clears that flag. A fresh output surface still needs its first drawing. `volume(float)` starts from a default of 1 and passes changes to mounted children. `displayScale()` measures device pixels per layout point and inherits the host value. It starts at zero before a scale is supplied. `childOpacity()` multiplies render opacity by host opacity. Two factors of 0.5 give 0.25.

To start again, choose what to reset. `Artboard::reset()` has an empty body at `src/artboard.cpp:3413`. `restartScripts()` restarts scripted objects and scripted interpolators with the current data at lines 1782–1808. For a fresh drawing and clock, request another file instance and player.

Release the player before its artboard. The scene stores a borrowed pointer in `include/rive/scene.hpp:92–96`. In `src/artboard.cpp:147–334`, the artboard removes its owned focus tree while callbacks can still reach siblings. It stops applicable audio, releases scripted interpolators and unbinds before disposing of the object graph. The file reference is declared first in `include/rive/artboard.hpp:129–134` so it outlives those members. The shared definitions remain available through cleanup.

Return to [sampling a letter](09-animation.md) to see what each independent clock writes into its own copy.
