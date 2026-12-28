# Follow a nickname through the native binding engine

Pretend two children share a scoreboard. One writes a team name on a card. The other copies it onto the board. Later someone corrects the spelling on the board itself. Who should update the card? What prevents each child from announcing the other child's correction forever?

Rive faces this problem whenever an editable text field shares a value with the game. A **binding** describes which values should agree, how to translate them and which side may write. The runtime also remembers which side actually changed. That last detail lets an edit survive the next update.

[The browser exercise](08a-binding.md) shows how a JavaScript listener sees a new nickname. Here we go below that wrapper into the C++ checkout at `../rive-runtime`, revision `c05023f65`. Source paths below start there unless specified. [The input chapter](08-input.md) explains the focus changes that let a player type.

## Find both ends of the connection

A view model describes named fields and their types. A view model instance holds actual values for one use of that description. Two players can share the Lobby definition without sharing their spelling of a name. A data context tells a particular part of the scene which instances are available.

In the game's `build/inventory.txt` at lines 132–139 and 155–156, the nickname connection has three important numbers. The path bytes are `00 00`. The target property key is 817. The flags equal 10.

| Piece | Question it answers | Interpretation here |
|---|---|---|
| First path number | Which model definition? | 0 selects Lobby in this file |
| Last path number | Which property in that model? | 0 selects nickname |
| Target key | Which field on the receiving object? | 817 selects text on TextInput |
| Flags | Which direction and order? | Both directions. Model to target runs first during reconciliation. |

The source is the view model value. The target is the editable field. Those names stay fixed when data travels backward. At `include/rive/generated/text/text_input_base.hpp:24` the generated declaration confirms the target.

```cpp
static const uint16_t textPropertyKey = 817;
```

The two zero bytes are two small integers. In `src/data_bind/data_bind_context.cpp:20–34` a binary reader decodes each unsigned integer using as many bytes as it needs. A large number might occupy several bytes, so path length cannot generally be inferred from byte length.

```cpp
while (!reader.reachedEnd())
{
  auto val = reader.readVarUintAs<uint32_t>();
  ids->push_back(val);
}
```

### Walk a path through a family of objects

In `src/data_bind/data_context.cpp:431–451` an empty numeric path returns a null pointer. Null means the lookup found no usable object. The context tries each local instance in order. It asks the parent context only after those attempts fail.

```cpp
for (auto& instance : m_ViewModelInstances)
{
  auto result = tryGetViewModelProperty(instance, path);
  if (result != nullptr)
  {
    return result;
  }
}
```

The helper at lines 300–329 first checks the model ID. One number alone would identify a model without selecting a property. That lookup also fails.

```cpp
if (instance == nullptr || instance->viewModelId() != path[0])
{
  return nullptr;
}
if (path.size() == 1)
{
  return nullptr;
}
```

For a teaching example, try the path [0, 3, 2]. The first number chooses a model. Property 3 must contain a view model reference. The helper follows that reference and requests property 2 from the child. A plain string in slot 3 ends this attempt. A null child also ends it. A different instance or parent context may still supply a complete match.

The final numeric lookup in `src/viewmodel/viewmodel_instance.cpp:163–174` compares stored property IDs. The number is an identifier. The code searches the array rather than assuming the ID equals a memory offset.

```cpp
for (auto value : m_PropertyValues)
{
  if (value->viewModelPropertyId() == id)
  {
    return value.get();
  }
}
return nullptr;
```

A name-based path follows a different rule. In `src/data_bind/data_bind_context.cpp:63–104` the first stored ID can identify a path in the file's resolver. Resolution replaces the stored IDs when the resolved path is nonempty. The method marks the attempt before asking the resolver. A later call to this same method can therefore return early even after an unsuccessful attempt.

At `src/data_bind/data_context.cpp:331–365,453–474` the relative lookup translates each ID into a property name. Here a single entry can succeed because it identifies a property directly. Check which representation the binding uses before diagnosing a one-element path.

```mermaid
flowchart TD
    A[Read source path] --> B{Numeric or relative?}
    B -->|Numeric| C[Match first ID to model]
    B -->|Relative| D[Resolve names in current model]
    C --> E[Follow intermediate model references]
    D --> E
    E --> F{Found final property?}
    F -->|No| G{Another instance or parent?}
    G -->|Yes| B
    G -->|No| H[Unbind a missing source]
    F -->|Yes| I{Same value object?}
    I -->|Yes| J[Reconcile allowed directions]
    I -->|No| K[Retain new value and bind]
```

The last decisions come from `DataBindContext::bindFromContext` at lines 89–129 of `src/data_bind/data_bind_context.cpp`. A live context with an unresolved source takes the unbind path. Passing a null context skips the body altogether. Those two failures have different consequences for an existing binding.

```cpp
if (vmSource != nullptr)
{
  clearSource();
  source(ref_rcp(vmSource));
  bind();
}
else
{
  unbind();
}
```

## Decode the direction without guessing

Imagine a row of switches worth 1, 2, 4, 8 and 16. Adding the switched-on numbers packs independent choices into one integer. The C++ expression `1 << 3` shifts a single bit left three positions. Its value is eight.

Read `include/rive/data_bind_flags.hpp:8–31` alongside `src/data_bind/data_bind.cpp:617–635,717–742`. One comment in the header reverses the direction numbers. The constants and the executing methods agree on zero for ToTarget and one for ToSource.

| Switch | Meaning in these methods |
|---:|---|
| 1 | Set the primary direction toward the model. With this bit clear, the primary direction points toward the target. |
| 2 | Allow both directions. |
| 4 | Skip registering the binding as a continuing source dependent. |
| 8 | Run model to target first when both directions have work. |
| 16 | Treat the path as name-based. |

The helper below explains why zero still allows a value to reach the screen.

```cpp
return enums::is_flag_set(flagsValue, DataBindFlags::TwoWay) ||
       !enums::is_flag_set(flagsValue, DataBindFlags::ToSource);
```

Lobby uses 10 = 8 + 2. Its primary conversion goes toward the field. A two-way update can travel back to the model. The once switch at `src/data_bind/data_bind.cpp:275–282` controls the source subscription. It does not destroy the binding after its first application.

```cpp
if (!bindsOnce())
{
  value->addDependent(this);
}
m_Source = value;
```

### Lab. Change one bit and predict six answers

Run this from the remake root with a C++17 compiler. It compiles six actual methods from the sibling source with a small substitute object that supplies the flags. It needs no renderer. Check the cited revision before extracting by line number.

Predict what changes when 10 becomes 11. The output columns are flags, to target, to source, primary toward source, model to target runs first, once and name-based.

```sh
mkdir -p build
src=../rive-runtime/src/data_bind/data_bind.cpp
{
  cat <<'CPP'
#include <cstdio>
#include "rive/data_bind_flags.hpp"
using namespace rive;
struct DataBind {
    unsigned bits;
    unsigned flags() const { return bits; }
    bool toTarget(), toSource(), bindsOnce(), isNameBased() const;
    bool isMainToSource(), sourceToTargetRunsFirst();
};
CPP
  sed -n '617,628p;717,742p' "$src"
  cat <<'CPP'
int main() {
    for (unsigned bits : {0u,1u,2u,4u,10u,11u,16u}) {
        DataBind d{bits};
        std::printf("%u %d %d %d %d %d %d\n",bits,
            d.toTarget(),d.toSource(),d.isMainToSource(),
            d.sourceToTargetRunsFirst(),d.bindsOnce(),d.isNameBased());
    }
}
CPP
} | c++ -std=c++17 -include initializer_list -I../rive-runtime/include \
    -x c++ - -o build/binding-flags && build/binding-flags
```

The two relevant rows are `10 1 1 0 1 0 0` and `11 1 1 1 1 0 0`. Both sides still participate. Only the primary direction changes. That can switch which side calls the forward converter. Compare 10 with 2 to isolate ordering instead. This test checks the flag methods independently of file parsing and rendering.

## Change the card and watch the work queue

Suppose the stored name changes from Kai to Sam. A generated setter in `include/rive/generated/viewmodel/viewmodel_instance_string_base.hpp:28–41` first rejects identical text. Setting Kai to Kai avoids all the following work.

```cpp
if (m_PropertyValue == value)
{
  return;
}
```

The setter stores the new string and calls the change hook. At `src/viewmodel/viewmodel_instance_string.cpp:10–20` that hook marks bindings dirty before reporting the value change. Dirty means a dependent calculation needs another look. The method in `src/viewmodel/viewmodel_instance_value.cpp:109–114` passes the reason to each registered dependent.

```cpp
m_dependents.forEach([value](ViewModelValueDependent* dependent) {
  dependent->addDirt(value, true);
});
```

A delegate is a separate listener that receives a value change. At lines 192–246 the instance updates a change sequence even if nobody listens. Deferred notifications set a pending flag. A callback that changes its own value cannot immediately enter the same delegate loop again. A snapshot permits removal during delivery. The loop skips entries that have since been cleared.

```cpp
if (delegate != nullptr)
{
  delegate->valueChanged();
}
```

A delegate callback and a completed update of the artwork are different milestones. The first can occur while the binding still waits in a queue.

### Mark the correct side

A user editing the visible text takes the opposite path. In `include/rive/generated/text/text_input_base.hpp:49–60` the text setter calls `notifyPropertyChanged(textPropertyKey)`. At `src/core.cpp:36–56` the target walks its observers. An observer for another property has no ordinary work here.

```cpp
if (o->propertyKey() == propertyKey)
{
  o->addDirt(ComponentDirt::BindingsTarget, false);
}
```

Model changes carry `Bindings`. Target changes carry `BindingsTarget`. Binding or rebinding requests reconciliation through `src/data_bind/data_bind.cpp:630–634`.

```cpp
return (toTarget() ? ComponentDirt::Bindings : ComponentDirt::None) |
       (toSource() ? ComponentDirt::BindingsTarget : ComponentDirt::None);
```

The vertical bar combines flags. During an ordinary model-only change there is no need to read yesterday's text back from a push-capable field. Doing so first could erase Sam before anybody sees it.

> **Key insight.** Direction says which writes are allowed. Dirt records where a change came from. Ordering decides which eligible write runs first. Those three decisions solve different problems.

### Drain work without losing a second edit

The guard in `src/data_bind/data_bind.cpp:651–708` ignores suppressed echoes and already recorded work. It retains the origin so a converter that advances over several frames can continue in the right direction. A collapsed object usually avoids queueing. A hidden artboard slot can still need a pass to release its previous contents.

```cpp
if (hasFlag(Flag::SuppressDirt) || ((m_Dirt & value) == value && !releases))
{
  // Already marked.
  return;
}
```

At `src/data_bind/data_bind_container.cpp:142–170,476–511` the container chooses a queue. Push-capable targets report changes through setters. Some computed properties have no suitable setter or change repeatedly during layout. The exceptions at `src/data_bind/data_bind.cpp:483–536` include computed node coordinates, width, height and path length. A reverse binding to those properties can require polling.

The container at lines 324–425 of `src/data_bind/data_bind_container.cpp` rejects recursive entry. It processes persistent bindings, then queued bindings capable of writing to the model, then ordinary model-to-target work. Within one binding, lines 275–322 handle converter dependencies first and check whether reverse application is permitted.

```cpp
bool wantsTargetToSource = applyTargetToSource &&
                           (dataBind->inPersistingList() ||
                            (d & ComponentDirt::BindingsTarget) ==
                                ComponentDirt::BindingsTarget);
```

The artboard's update pass calls `updateDataBinds()` at `src/artboard.cpp:3344–3352`. Some state machine passes explicitly call `updateDataBinds(false)` at `src/animation/state_machine_instance.cpp:6589,6617`. An identical dirty bit can therefore produce different work depending on the caller.

The container captures the current dirt and clears it before applying either direction. It can then preserve new work raised during the operation. Pending queues move into place after traversal. Additions precede removals and deferred deletion. A binding registered and removed during one iteration should finish absent.

```mermaid
sequenceDiagram
    participant T as Text field
    participant B as Two way binding
    participant Q as Container
    participant M as Model and validator
    T->>B: Text property changed
    B->>Q: Queue target change
    Q->>B: Capture and clear current dirt
    B->>B: Suppress own notifications
    B->>M: Apply requested string
    M->>M: Validator adjusts string
    B->>B: Restore notifications and compare
    B->>Q: Queue model correction
    Q->>B: Process pending work on another pass
    B->>T: Display corrected value
```

## Send a value without starting an echo

The binding chooses a typed helper at `src/data_bind/data_bind.cpp:306–359`. For string output it allocates DataBindContextValueString. The helper reads the current source through `src/data_bind/context/context_value.cpp:105–119`. At `src/data_bind/context/context_value_string.cpp:13–45` it calculates a string and ordinarily calls `CoreRegistry::setString`. Named choices for Solo, scripted transitions and drawing rules have separate branches.

Writing the target could immediately notify the binding doing the writing. At `src/data_bind/data_bind.cpp:576–585` the binding suppresses its own notifications while applying the value. It also refreshes the cached target so a later comparison knows what it wrote.

```cpp
m_ContextValue->refreshTargetValue(this);
suppressDirt(false);
```

For a field edit, `src/data_bind/context/context_value.cpp:177–201` selects the source type. The template in `include/rive/data_bind/context/context_value.hpp:120–163` checks whether the target changed or its cache became invalid. It copies the requested scalar before applying it.

```cpp
const U appliedValue = value->template as<T>()->value();
dataBind->suppressDirt(true);
auto source = dataBind->source();
source->as<V>()->applyValue(value->template as<T>());
dataBind->suppressDirt(false);
```

Imagine a validator removes a trailing space. A request for “Sam ” becomes “Sam” during the call. Blindly suppressing every notification would leave the extra space visible. Lines 145–158 compare the result with the saved request. A correction marks `Bindings` for another pass. Two floating-point NaN values receive special handling because their ordinary inequality could otherwise suggest a correction.

This validator is a teaching example. The supplied nickname records establish the connection. They do not establish this particular trimming rule.

## Convert a value and test the return trip

Suppose a 90-second countdown drives a bar from 20 to 200 pixels. A converter translates a value from one range into another. This example uses a linear RangeMapper with no custom interpolator. It illustrates a runtime facility independent of the lobby records.

In `include/rive/data_bind/context/context_value.hpp:71–115` the primary direction calls convert. The other direction calls reverseConvert. Without a converter the existing value passes through.

```cpp
auto dataValue = converter != nullptr
                     ? isMainDirection
                           ? converter->convert(input, dataBind)
                           : converter->reverseConvert(input, dataBind)
                     : input;
```

At `src/data_bind/converters/data_converter_range_mapper.cpp:69–135` the mapper can clamp an outlying input before wrapping it. It then computes the fraction of the input interval travelled.

```cpp
float perc = (value - minInput) / (maxInput - minInput);
```

At 30 seconds the fraction is one third. The output calculation weights the high endpoint by one third and the low endpoint by two thirds. The answer is 80 pixels.

```cpp
m_output.value(perc * maxOutput + (1 - perc) * minOutput);
```

The reverse helper at lines 138–146 exchanges the two ranges.

```cpp
return calculateRange(input, minOutput, maxOutput, minInput, maxInput);
```

Challenge yourself with 120 seconds. Enable the upper clamp. Predict the bar width and the seconds recovered by reverse conversion. The clamp reduces 120 to 90. The bar reaches 200 pixels. The reverse calculation returns 90. Once several inputs share the same output, the original value cannot be recovered from that output alone.

A reverse call also cannot automatically undo a nonlinear easing curve. This helper reuses the same calculation with exchanged limits. Interpolation type zero can step directly to an endpoint when the custom interpolator branch does not run. Avoid equal input endpoints in the division. Equal output endpoints have their own constant-value branch.

For converter groups, `src/data_bind/converters/data_converter_group.cpp:24–51` applies forward operations in insertion order and reverse operations backward. If the first operation adds two and the second multiplies by three, an input of four becomes eighteen. Undo multiplication first to get six. Then subtract two to recover four. Reversing the list helps only when the individual operations preserve enough information.

## Reorder a list while listeners are awake

Imagine a substitute enters a lineup before the captain. The captain is still the same person but the captain's row changes. A model instance identifies the person. Its list index describes a position that can change.

In `src/viewmodel/viewmodel_instance_list.cpp:130–158` insertion updates parent bookkeeping, assigns indices and reports list changes. The index may equal the current size for an append. A negative index or an index beyond that size fails. `item` at lines 317–324 returns null outside the valid range.

For entries declaring an index symbol, the helper at lines 73–86 postpones delegate delivery while writing each new number.

```cpp
symbol->deferDelegation();
symbol->propertyValue((uint32_t)i);
```

Lines 98–102 separate the write pass from the reporting pass.

```cpp
size_t end = writeListIndices(start);
reportListIndices(start, end);
```

Without this separation a callback for row zero might inspect row one before it had moved. Reporting at lines 89–96 retains an item reference while a callback runs. Callbacks can remove entries and change the size of the underlying array.

Try the same instance A in two places, [A, B, A]. A single index property cannot represent two distinct positions. This implementation keeps the last occurrence. A's symbol shows 2. Remove the final row. The helper `writeLastIndexOf` at lines 104–128 scans backward for a remaining reference and can restore 0. The guard skips that scan when there is no index symbol. Use distinct instances if two cards need independent row values.

## Disconnect in the right order

A reference-counted pointer such as `rcp` keeps an object available while owners retain it. An observer registration is a different relationship. Leaving a raw observer on a destroyed object can turn a later edit into an invalid access.

At `src/data_bind/data_bind.cpp:275–303,361–378` the source is retained and an old subscription is removed before registering again. A repeated registration on the linked target observer list could otherwise create a cycle. At lines 416–433 unbind disconnects the source, removes the target observer, unbinds the converter and deletes the typed helper.

```cpp
if (hasFlag(Flag::Observing) && m_target != nullptr)
{
  m_target->removePropertyObserver(this);
  setFlag(Flag::Observing, false);
}
```

Destruction can also begin at the target. In `src/core.cpp:24–34` the target saves the next pointer before notifying each observer. The notification can clear the present link.

```cpp
DataBind* next = o->nextObserver();
o->onTargetDestroyed();
o = next;
```

A context has separate obligations. `src/data_bind/data_context.cpp:24–57` detaches dependent containers from surviving model instances. Otherwise a host retaining a model after closing the artboard could write through a dead container.

When a nickname stops updating, check the two endpoints, then the path, then the direction bits. Inspect whether the expected notification was queued and whether the current pass permits the requested direction. Finally check whether the host is still editing a copy that the scene replaced. This order separates missing data, skipped work and lifetime errors before touching the renderer.
