# Follow a key, a pointer and a nickname through the game

The same physical key can request a pass or enter a letter. The browser first decides which page element receives the key. The Rive focus tree then decides which object can act on it. The game file contains a state machine that can move focus between the match and the nickname editor. This chapter traces those decisions and the data that controls them.

Read [the frame loop](07-frame.md) for scheduling and [the artboard inventory](01-architecture.md) for the file structure. Source paths below use the sibling checkouts. The inventory line numbers refer to the output of `python3 design/inventory.py 81*.riv`. The recording supplies the control labels. The binary does not tell us every rule the game applies to a pass.

## Start with the letter S

Imagine a cursor blinking in the name box. Type S. The name should change. Now put focus back on the pitch. The same key can mean pass. Focus names the object currently receiving keyboard input. A listener is code waiting for an action. A modifier is a key such as Shift that changes another key's meaning.

The following trace has three kinds of evidence. The recorded guide labels a button. The file identifies the objects eligible for focus. The browser source explains how a key can reach one of them. Only a live trace could show which object handled a particular press in the video.

## Separate a physical press from a printable character

A physical key has a location. The text it produces depends on the keyboard layout, modifier keys and composition. For example, a text input method can combine several presses into one character. Sending each press directly into the nickname would insert incorrect text.

At `rive-wasm/js/src/rive.ts:3511–3539`, `ensureKeyboardInteractions()` checks that listeners are enabled, a window exists and the canvas is a page element. It selects a machine with focus nodes. If the canvas has no useful tab order, it sets one. The interaction object receives a wake callback.

`../rive-wasm/js/src/rive.ts:3521–3524`

```ts
const smWithFocusNodes = this.focusStateMachine;
if (!smWithFocusNodes) {
  return;
}
```

The keyboard map at `rive-wasm/js/src/utils/keyMap.ts:10,46,66,170,222,229` assigns 32 to Space, 83 to S and 262 to the right arrow. The key-down handler at `rive-wasm/js/src/utils/registerKeyboardInteractions.ts:348–350,408–420` ignores composition events. On the normal branch, it maps the event and submits the press.

`../rive-wasm/js/src/utils/registerKeyboardInteractions.ts:410–413`

```ts
const key = keyboardEventToRiveKey(event);
let consumed =
  key !== null &&
  this.mainSm.keyInput(key, modifiersFromEvent(event), true, event.repeat);
```

For a first S press without modifiers, the machine receives 83, zero, true and false. A repeated press sets the last argument to true. A release sets the last two arguments to false. The release branch also checks whether another widget already claimed the key at lines 446–454.

`../rive-wasm/js/src/utils/registerKeyboardInteractions.ts:454–454`

```ts
this.mainSm.keyInput(key, modifiersFromEvent(event), false, false);
```

The browser applies extra gates before an ordinary press. See `rive-wasm/js/src/utils/registerKeyboardInteractions.ts:344–409`. It skips composition, including key code 229, and checks ownership of focus. Tab has its own traversal branch. A semantic widget that already acted can claim the key before ordinary dispatch. Its saved code also filters the matching release.

An unconsumed arrow without a shortcut modifier can move focus. An active text session can instead use a browser input element as a proxy. The proxy lets the browser finish composing text before insertion. At lines 422–433, a printable key outside an active proxy session reaches a separate operation if the focus target expects keyboard input.

`../rive-wasm/js/src/utils/registerKeyboardInteractions.ts:431–433`

```ts
if (!this.textInputSessionActive && expectsKeyboardInput) {
  this.mainSm.textInput(event.key);
}
```

Even when the physical key was consumed, the printable branch can still send text. The diagram below ends at physical dispatch. The browser makes its printable decision separately.

The recorded guide associates S with Pass. The source above proves how a game can receive S. It does not establish a pass speed or the exact selection of a receiving player.

## Follow a press through the focus tree

A focus tree contains the objects eligible for keyboard input. A capture listener can claim a press on the way to the target. Otherwise the focused object gets a chance to act. Its parents can see a key that it leaves unhandled. This second direction is called bubbling.

The browser binding in `rive-wasm/wasm/src/bindings.cpp:1434–1445` forwards the key to the C++ state machine. In `rive-runtime/src/animation/state_machine_instance.cpp:8938–8950`, the machine cannot handle a key without its focus manager.

`../rive-runtime/src/animation/state_machine_instance.cpp:8944–8949`

```cpp
if (!focusManager())
{
    return false;
}
auto* fm = focusManager();
return fm->keyInput(key, modifiers, isPressed, isRepeat);
```

At `rive-runtime/src/input/focus_manager.cpp:1392–1453`, the manager first drops hidden focus targets. A new press clears a stale claim for that key. The manager records the node that captures the press. Repeats and release travel only as far as the recorded boundary. If no node captures the press, the upward search starts here.

`../rive-runtime/src/input/focus_manager.cpp:1445–1453`

```cpp
FocusNode* node = m_primaryFocus.get();
while (node != nullptr)
{
    if (node->keyInput(key, modifiers, isPressed, isRepeat))
    {
      return true;
    }
    node = node->parent();
}
```

**Key insight.** The capture rule protects the whole keystroke. If a menu intercepts Right, a player underneath should not receive a stream of repeats for a press that never reached the game. The stored boundary prevents exactly that mismatch.

```mermaid
flowchart TD
    A["First key down"] --> B{"Composition active?"}
    B -->|Yes| C["Leave text composition to the browser"]
    B -->|No| O{"Inside active focus domain and eligible?"}
    O -->|No| P["Skip Rive dispatch"]
    O -->|Yes| T{"Tab with focus nodes?"}
    T -->|Yes| U["Offer focused Tab or traverse if unclaimed"]
    T -->|No| V{"Overlay claimed key?"}
    V -->|Yes| W["Remember code and return"]
    V -->|No| D["Map the physical key"]
    D --> E{"Rive key and focus manager available?"}
    E -->|No| F["No physical key handler"]
    E -->|Yes| G{"Capture listener claims press?"}
    G -->|Yes| H["Keep claim through repeats and release"]
    G -->|No| Q{"Primary focus exists?"}
    Q -->|No| N
    Q -->|Yes| I["Ask primary focus node"]
    I --> J{"Handled?"}
    J -->|Yes| K["Return true"]
    J -->|No| L{"Parent present?"}
    L -->|Yes| M["Ask parent"]
    M --> J
    L -->|No| N["Return false"]
```

At `rive-runtime/src/animation/keyboard_listener_group.cpp:139–162`, a group for a scripted drawable can call the script directly when it requests keyboard input. The native offline player forwards events to a hosted artboard. The hosted path at `rive-runtime/src/animation/state_machine_instance.cpp:8952–8979` additionally handles Tab traversal when the child left the key unclaimed. At a traversal edge, focus can return to the parent.

## Map a pointer back onto the artboard

A browser pointer uses coordinates relative to the window. A Rive listener uses artboard coordinates. Page position, fitting and alignment can all change the relationship. In `rive-wasm/js/src/utils/registerTouchInteractions.ts:444–475`, the browser code constructs the transform used to fit the artboard. It then inverts that transform.

`../rive-wasm/js/src/utils/registerTouchInteractions.ts:456–457`

```ts
const invertedMatrix = new rive.Mat2D();
forwardMatrix.invert(invertedMatrix);
```

The handler subtracts the canvas origin before applying the inverse. Lines 461–470 also release the temporary vectors.

`../rive-wasm/js/src/utils/registerTouchInteractions.ts:461–467`

```ts
const canvasX = clientX - boundingRect.left;
const canvasY = clientY - boundingRect.top;
const canvasCoordinatesVector = new rive.Vec2D(canvasX, canvasY);
const transformedVector = rive.mapXY(
  invertedMatrix,
  canvasCoordinatesVector,
);
```

Suppose a 1280 × 720 artboard fills a 640 × 360 rectangle at page position (100, 50). A press at (420, 230) first becomes (320, 180). The inverse scale multiplies both coordinates by two. The game receives (640, 360). This shortcut works here because the aspect ratios match and the example has no additional translation. If a canvas has margins from fitting, the inverse also removes those margins.

At lines 615–637 the handler checks whether a secondary button has a matching listener. It passes the point, pointer identifier and button to `pointerDown`. This identifier keeps two simultaneous fingers distinct. After dispatch the browser runs a zero-time update.

`../rive-wasm/js/src/utils/registerTouchInteractions.ts:637–637`

```ts
advanceAndDrain(0, { pointerDown: true });
```

This can change focus before the browser finishes the pointer event. It does not spend a display interval of game time. At lines 641–649, a touch release also sends an exit. A finger lifted from the glass has no remaining hover location.

## Decode the lobby directly from the export

The `Lobby` view model defines three properties. An instance holds their current values. The export assigns the default instance to the main artboard through the model reference. See `build/inventory.txt:132–140,152–157,174–207` and the default-instance creation in `rive-runtime/src/scripted/decoded_file.cpp:110–120`.

| Encoded path | Decoded integers | Source | Target or use |
|---|---|---|---|
| `0000` | 0, 0 | String `nickname` | Text input property 817 |
| `0001` | 0, 1 | Boolean `editing` | Condition property 634 |
| `0002` | 0, 2 | Trigger `nextPlayer` | Condition property 686 |

In `rive-runtime/src/data_bind/data_bind_context.cpp:20–34`, the runtime decodes unsigned integers with variable byte lengths. In these examples, each integer fits in a single byte.

`../rive-runtime/src/data_bind/data_bind_context.cpp:29–33`

```cpp
while (!reader.reachedEnd())
{
    auto val = reader.readVarUintAs<uint32_t>();
    ids->push_back(val);
}
```

At `rive-runtime/src/data_bind/data_context.cpp:297–330,431–451`, the first integer selects a matching view model. The last selects a property. Intermediate entries would follow nested model references. An empty path or a missing instance fails lookup. The context also searches its parent when local instances do not supply the property.

At `rive-runtime/src/data_bind/data_bind_context.cpp:89–128`, a new source clears the previous source and calls `bind()`. Failed resolution calls `unbind()`. An unchanged source can still need reconciliation when both ends have changed.

The nickname field allows ten characters, selects all text on focus and has one line. The binding flags equal 10. This is the sum of 2 and 8. The declarations in `rive-runtime/include/rive/data_bind_flags.hpp:12–25` identify these two bits.

`../rive-runtime/include/rive/data_bind_flags.hpp:16–16`

```cpp
TwoWay = 1 << 1,
```

`../rive-runtime/include/rive/data_bind_flags.hpp:22–22`

```cpp
SourceToTargetRunsFirst = 1 << 3,
```

Read `1 << 3` as starting with one and doubling three times. That gives eight. Flags let one number record several choices. In binary, ten is 1010. Reading from the right, the second and fourth positions are on. In this file those positions permit changes in both directions and give the model the first turn.

The field and the model can update each other. When both directions need work and writing back is enabled, the model-to-field direction runs first. In `rive-runtime/src/data_bind/data_bind_container.cpp:296–321`, the container clears the captured work before either update. A correction raised by the new update can then survive for another pass. An edit only on the text side does not force a stale model value into the field. At `rive-runtime/src/data_bind/data_bind.cpp:623–634`, separate change flags track the two directions. To check the target and defaults in the installed command-line tool, run these queries.

```sh
rive schema TextInput
rive schema TransitionViewModelCondition
rive schema TransitionValueBooleanComparator
rive schema FocusActionTarget
rive schema ListenerInputType
```

## Read the two focus states

The machine `Café Corner` enters state 3. A state action asks for node 6, the scripted layout. State 4 asks for node 15, the nickname input. The numbers belong to different lists. A state number identifies a state within its layer. A node number identifies an object on the artboard.

```mermaid
stateDiagram-v2
    [*] --> Match
    state "State 3 requests node 6" as Match
    state "State 4 requests node 15" as Name
    Match --> Name: editing equals true
    Name --> Match: nextPlayer changes
    Name --> Match: editing equals false
```

The second Boolean comparator has no stored value at `build/inventory.txt:201`. Its schema default is false. The comparison operation defaults to equality. The trigger branch at lines 190–195 is independent of that Boolean test. The additional `Focus nickname` listener on node 28 uses input value 3, which means pointer up. Its action can request node 15 directly.

At `rive-runtime/src/animation/focus_action_target.cpp:14–41`, `perform` resolves a node and scans its children for `FocusData`. The action queues that child's focus request. A missing node, wrong type or absent focus child produces no request. The [frame update](07-frame.md) checks the request after layout.

## Distinguish triggers from reported events

A classic state machine input and a view model trigger have different storage. In `rive-runtime/src/animation/state_machine_input_instance.cpp:99–107`, the input is a Boolean latch.

`../rive-runtime/src/animation/state_machine_input_instance.cpp:99–107`

```cpp
void SMITrigger::fire()
{
  if (m_fired)
  {
    return;
  }
  m_fired = true;
  valueChanged();
}
```

Two calls before the reset leave one pending signal. `StateMachineInstance::advance` calls `advanced()` at `rive-runtime/src/animation/state_machine_instance.cpp:7012–7019`. The trigger clears its latch in `rive-runtime/include/rive/animation/state_machine_input_instance.hpp:113–120`.

The lobby instead has a view model trigger. At `rive-runtime/include/rive/viewmodel/viewmodel_instance_trigger.hpp:36`, the trigger increments an integer.

`../rive-runtime/include/rive/viewmodel/viewmodel_instance_trigger.hpp:36–36`

```cpp
void trigger() { propertyValue(propertyValue() + 1); }
```

In `rive-runtime/src/animation/transition_viewmodel_condition.cpp:1214–1225,52–66`, a trigger comparison checks whether its bound source changed for the layer. A change from 7 to 8 can satisfy the condition. This is not a guarantee of one separate state transition per increment.

Reported events have their own queue. At `rive-runtime/src/animation/state_machine_instance.cpp:7841–7862` the runtime retains an event and a delay. Lines 6611–6630 copy a delivery batch before clearing the pending list. A listener can report another event during delivery without modifying its current batch. The loop permits up to 100 iterations. The browser reads these reports at `rive-wasm/js/src/rive.ts:4243–4278`. This mechanism alone does not establish that the game's score uses a named Rive event.

Next, see [how an animation samples keys](09-animation.md) or [how visual effects react to an event](10b-effects.md).
