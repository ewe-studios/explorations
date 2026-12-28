# 36 · Why one tap can move two layers and still miss a kick

Imagine pressing one button. The player starts a kick and a small star flashes. Why doesn't the same press also skip the kick and start recovery?

A **state** names what one part of the picture is doing. A **layer** keeps one current state and its own clocked activity. A **transition** is an arrow to another state. Its **conditions** are questions that must all answer yes. You can give the body and the star separate layers. Both can see the same press.

> **Key insight** — Testing a button leaves it available. Choosing a winning arrow marks the button used for that layer. The time when the button expires depends on which input system supplied it.

Start with [where a press lands](08-input.md) and [how bindings reach runtime properties](08a-binding.md). Here we follow the sibling C++ checkout at c05023f65. The kicking example is a teaching graph. The editable [match simulation](21-simulation.md) uses Luau for its decisions.

## Read a real graph before reading its interpreter

In build/inventory.txt find the record labeled 10029918 in the supplied export. Café Corner gives us a smaller puzzle than the whole match. Count states from zero within this layer. Count component targets separately. Target 15 identifies a focus destination, while state 4 names the behavior requesting it.

```mermaid
flowchart LR
  AA["0 Any · no arrows here"]
  X["1 Exit · no incoming arrow here"]
  E["2 Entry"] --> G["3 Request focus on component 6"]
  G -->|"editing true"| N["4 Request focus on component 15"]
  N -->|"first · nextPlayer pulse"| G
  N -->|"second · editing false"| G
```

The records at 10030004 and 10030033 both aim at 3. If both tests pass, choosing the first also uses the pulse. Swapping the arrows could leave it available later in the search. The export establishes the wiring. It cannot tell us which condition actually won in the recording. Nor does requesting focus guarantee that a hidden target receives it.

The file defines the graph. An **instance** carries the changing data for one running copy. During import the layer records its special states. A missing Entry fails validation.

`../rive-runtime/src/animation/state_machine_layer.cpp:45–52`

```cpp
// Removed m_Exit and m_Any from this validation in order to be able to
// support states with no exit or any state in the future once this runtime
// has been around for some time
if (m_Entry == nullptr)
{
  // The layer is corrupt, we must have an entry state.
  return StatusCode::InvalidObject;
}
```

Entry is the initial current state. An ordinary arrow must take us onward. Any supplies extra arrows during search and gets a separate instance on demand. Exit gives the layer somewhere quiet to go. The base system state contributes no animated pose. Reaching Exit alone neither destroys the machine nor prevents a later Any arrow from winning.

`../rive-runtime/src/animation/state_machine_instance.cpp:193–198`

```cpp
void init(StateMachineInstance* smi, const StateMachineLayer* layer)
{
  assert(m_layer == nullptr);
  m_layer = layer;
  changeState(smi, m_layer->entryState());
}
```

`../rive-runtime/src/animation/system_state_instance.cpp:10–16`

```cpp
void SystemStateInstance::advance(
    float seconds,
    StateMachineInstance* stateMachineInstance)
{}
void SystemStateInstance::apply(ArtboardInstance* artboard, float mix) {}

bool SystemStateInstance::keepGoing() const { return false; }
```

## Predict the winner

Follow a layer that needs a search. A running blend with early exit disabled blocks even Any. The blocked path still records the view model search boundary. An interrupt such as a menu opening must account for that gate.

`../rive-runtime/src/animation/state_machine_instance.cpp:658–669`

```cpp
bool updateState(StateMachineInstance* smi)
{
  // Don't allow changing state while a transition is taking place
  // (we're mixing one state onto another) if enableEarlyExit is not true.
  if (isTransitioning() && !m_transition->enableEarlyExit())
  {
    // A view model change pending while this layer can't change state
    // still expires with the frame, instead of waiting for a search
    // that can act on it.
    smi->markViewModelChangesSearched(this);
    return false;
  }
```

```mermaid
flowchart TD
  A["Layer needs a search"] --> B{"Protected mix still running?"}
  B -->|yes| Z["Skip search this frame"]
  B -->|no| C["Prepare reads and check settled flag"]
  C -->|settled| Z
  C -->|search| D{"Any has a winner?"}
  D -->|no| E{"Current has a winner?"}
  D -->|yes| F["Mark inputs used and change state"]
  E -->|yes| F
  E -->|no| G["Check eligibility to settle"]
  F --> H["Apply pose"]
  H --> B
```

`../rive-runtime/src/animation/state_machine_instance.cpp:694–702`

```cpp
smi->markViewModelChangesSearched(this);
if (tryChangeState(smi, m_anyStateInstance))
{
  return true;
}
if (tryChangeState(smi, m_currentState))
{
  return true;
}
```

Inside each group the default order follows stored transitions. A destination equal to the current state fails the candidate check. This matters for Any. Holding a button that asks for Running cannot restart Running through that arrow every search.

`../rive-runtime/src/animation/state_machine_instance.cpp:796–801`

```cpp
bool canChangeState(const LayerState* stateTo)
{
  return !(
      (m_currentState == nullptr ? nullptr : m_currentState->state()) ==
      stateTo);
}
```

A disabled arrow fails immediately. Otherwise one false answer stops evaluation. Put two tests on one arrow for “pressed AND grounded.” Use separate arrows to the same destination for “pressed OR timer elapsed.” An unconditional arrow ahead of both shadows them when eligible.

`../rive-runtime/src/animation/state_transition.cpp:163–175`

```cpp
if (isDisabled())
{
  return AllowTransition::no;
}

for (size_t i = 0; i < conditionCount(); ++i)
{
  auto* condition = this->condition(i);
  if (!condition->evaluate(stateMachineInstance, layerInstance))
  {
    return AllowTransition::no;
  }
}
```

A classic Boolean uses equal for true and notEqual for false. Number inputs support six comparisons, including exact equality. With a speed increasing from 3.9 to 4.1, “equals 4” misses. Use “at least 4” for a threshold. In the Boolean and trigger checks a null input passes for forward compatibility. Inspect unresolved inputs when an arrow fires unexpectedly.

`../rive-runtime/src/animation/transition_bool_condition.cpp:21–30`

```cpp
  auto inputInstance = stateMachineInstance->input(inputId());
  if (inputInstance == nullptr)
  {
    return true;
  }
  auto boolInput = static_cast<const SMIBool*>(inputInstance);

  return (boolInput->value() && op() == TransitionConditionOp::equal) ||
         (!boolInput->value() && op() == TransitionConditionOp::notEqual);
}
```

Focus checks resolve a component and count focus held by a descendant. A missing manager fails. A view model comparison can instead ask whether the source behind a binding changed. This distinguishes a persistent value from a notification that someone wrote it.

`../rive-runtime/src/animation/transition_viewmodel_condition.cpp:54–66`

```cpp
auto bindableInstance = stateMachineInstance->bindablePropertyInstance(
    m_bindableProperty);
auto dataBind = stateMachineInstance->bindableDataBindToTarget(
    bindableInstance);
if (dataBind != nullptr)
{
  auto source = dataBind->source();
  if (source != nullptr &&
      stateMachineInstance->viewModelValueChanged(source, layerInstance))
  {
    return true;
  }
}
```

### Two clocks on one arrow

**Exit time** decides when an arrow may win. **Duration** decides how long to mix after it wins. The exit check uses the candidate source animation. An Any system state lacks that animation clock. Later, the pose being mixed out still comes from the actual current state.

`../rive-runtime/src/animation/state_transition.cpp:203–217`

```cpp
    // There's only one iteration in oneShot,
    if (exitTime <= duration && animationFrom->loop() != Loop::oneShot)
    {
      // Get exit time relative to the loop lastTime was in.
      exitTime += std::floor(lastTime / duration) * duration;
    }

    // TODO: needs a looking for speed
    if (time < exitTime)
    {
      return AllowTransition::waitingForExit;
    }
  }
}
return AllowTransition::yes;
```

Suppose a clip loops every two seconds. Set exit time to 50 percent. The previous sample was 4.2 seconds. Divide 4.2 by 2 and round down to get two complete loops. Add the one-second threshold to four seconds. At 4.9 the result is waiting. At 5.0 and 5.1 it passes. This is a window. You need no sample precisely on the beat.

The shift uses the previous total time for a repeating clip when the threshold fits one duration. Avoid extrapolating this example to reverse playback. The implementation itself flags ping-pong questions. A waiting result keeps the search alive. A later eligible arrow can win immediately.

`../rive-runtime/src/animation/state_machine_instance.cpp:938–960`

```cpp
for (size_t i = 0, length = stateFrom->transitionCount(); i < length; i++)
{
  auto transition = stateFrom->transition(i);
  if (canChangeState(transition->stateTo()))
  {

    auto allowed = transition->allowed(stateFromInstance, smi, this);
    if (allowed == AllowTransition::yes)
    {
      transition->evaluatedRandomWeight(transition->randomWeight());
      transition->useLayerInConditions(smi, this);
      return transition;
    }
    else
    {
      transition->evaluatedRandomWeight(0);
      if (allowed == AllowTransition::waitingForExit)
      {
        m_waitingForExit = true;
      }
    }
  }
}
```

A Random source instead totals eligible weights and scans cumulative intervals. Weights 1 and 3 create four tickets. A draw of 0.24 times four lands at 0.96 in the first interval. At 0.25 the product is exactly one. Strict greater-than puts it in the second interval. Zero total yields no winner. Each group runs its own contest.

`../rive-runtime/src/animation/state_machine_instance.cpp:904–923`

```cpp
if (totalWeight > 0)
{
  double randomWeight = randomValue() * totalWeight * 1.0;
  double currentWeight = 0;
  size_t index = 0;
  StateTransition* transition;
  while (index < stateFrom->transitionCount())
  {
    transition = stateFrom->transition(index);
    double transitionWeight = (double)transition->evaluatedRandomWeight();
    if (currentWeight + transitionWeight > randomWeight)
    {
      transition->useLayerInConditions(smi, this);
      return transition;
    }
    currentWeight += transitionWeight;
    index++;
  }
}
return nullptr;
```

## Follow two kinds of button

A classic SMITrigger holds one fired bit. Firing twice before the same search does not create a queue of two kicks. The test checks that bit and the layer's usage record.

`../rive-runtime/src/animation/transition_trigger_condition.cpp:29–33`

```cpp
if (triggerInput->m_fired && !triggerInput->isUsedInLayer(layerInstance))
{
  return true;
}
return false;
```

Only the winner calls useLayerInConditions. This explains why a high-priority arrow can test the press, fail its grounded check and still leave a lower-priority arrow able to use the press.

`../rive-runtime/src/animation/state_transition.cpp:235–244`

```cpp
void StateTransition::useLayerInConditions(
    StateMachineInstance* stateMachineInstance,
    StateMachineLayerInstance* layerInstance) const
{
  for (size_t i = 0; i < conditionCount(); ++i)
  {
    auto* condition = this->condition(i);
    condition->useInLayer(stateMachineInstance, layerInstance);
  }
}
```

After the layers and data bindings advance, the input cleanup runs. Even the inner advance with zero seconds reaches this cleanup. A press blocked by exit time can disappear before the next sample. For a forgiving game, store a pending kick in gameplay data with an expiry time. Accept it once when legal and clear it. Test just inside and outside that deadline.

`../rive-runtime/include/rive/animation/state_machine_input_instance.hpp:118–122`

```cpp
void advanced() override
{
  m_fired = false;
  m_usedLayers.clear();
}
```

A **view model** is a set of named values shared with the picture. Think of each change as getting a numbered receipt. A layer checks whether the receipt is newer than its baseline. It also rejects a value already used by that layer in the window.

`../rive-runtime/src/animation/state_machine_instance.cpp:8708–8721`

```cpp
auto* bindables = this->bindables();
if (bindables == nullptr ||
    value->changeSequence() <= changeBaselineFor(layer))
{
  return false;
}
for (const auto& used : bindables->changesUsed)
{
  if (used.first == layer && used.second == value)
  {
    return false;
  }
}
return true;
```

Suppose A finishes searching at receipt 40. B then writes receipt 41. With separate windows and no further A search, A starts the next frame with baseline 40. It can still see 41. Moving every baseline to the latest global receipt would lose that change. The new-frame branch clears the used pairs. Inner passes preserve them.

`../rive-runtime/src/animation/state_machine_instance.cpp:6963–6977`

```cpp
if (auto* windows = bindables->layerChanges.get())
{
  uint64_t earliest = std::numeric_limits<uint64_t>::max();
  for (size_t i = 0; i < m_layerCount; i++)
  {
    windows[i].baseline = windows[i].searched;
    earliest = std::min(earliest, windows[i].baseline);
  }
  bindables->changeBaseline = earliest;
}
else
{
  bindables->changeBaseline = bindables->changeSearched;
}
bindables->changesUsed.clear();
```

## Turn a winning arrow into pixels

The runtime saves the outgoing state and flushes pending layer writes. A flush makes earlier edits visible before actions read properties and a reset captures them. The outgoing end events and actions precede incoming start events and actions. A return to the previous state can reuse its instance if restart succeeds.

`../rive-runtime/src/animation/state_machine_instance.cpp:815–826`

```cpp
// Fire end events for the state we're changing from.
if (m_currentState != nullptr)
{
  fireEvents(
      smi,
      StateMachineFireOccurance::atEnd,
      m_currentState->state()->events());
  performListenerActions(
      smi,
      StateMachineFireOccurance::atEnd,
      m_currentState->state()->listenerActions());
}
```

`../rive-runtime/src/animation/state_machine_instance.cpp:857–868`

```cpp
// Fire start events for the state we're changing to.
if (m_currentState != nullptr)
{
  fireEvents(
      smi,
      StateMachineFireOccurance::atStart,
      m_currentState->state()->events());
  performListenerActions(
      smi,
      StateMachineFireOccurance::atStart,
      m_currentState->state()->listenerActions());
}
```

Transition start follows the state change. A zero-duration transition finishes immediately. Otherwise completion fires once when progress reaches one. The outgoing animation can hold its exit pose. The new state receives any spilled time from the outgoing animation, which avoids dropping leftover playback time.

`../rive-runtime/src/animation/state_machine_instance.cpp:1010–1031`

```cpp
m_transition = transition;
m_transitionDurationProperty = smi->findTransitionPropertyInstance(
    transition,
    StateTransitionBase::durationPropertyKey);
fireEvents(smi, StateMachineFireOccurance::atStart, transition->events());
performListenerActions(
    smi,
    StateMachineFireOccurance::atStart,
    transition->listenerActions());
if (resolvedDuration() == 0)
{
  m_transitionCompleted = true;
  fireEvents(smi, StateMachineFireOccurance::atEnd, transition->events());
  performListenerActions(
      smi,
      StateMachineFireOccurance::atEnd,
      transition->listenerActions());
}
else
{
  m_transitionCompleted = false;
}
```

`../rive-runtime/src/animation/state_machine_instance.cpp:1066–1084`

```cpp
if (m_currentState != nullptr)
{
  auto advanceTime = 0.0f;
  if (m_stateFrom != nullptr)
  {
    if (m_stateFrom->state()->is<AnimationState>())
    {

      auto instance = static_cast<AnimationStateInstance*>(m_stateFrom)
                          ->animationInstance();

      advanceTime = instance->spilledTime();
    }
  }
  m_currentState->advance(advanceTime, smi);
}
m_mix = 0.0f;
updateMix(smi, 0.0f);
m_waitingForExit = false;
```

A bound duration is rounded and clamped below at zero. Without a binding the authored value wins. A duration of 200 milliseconds gives 0.2 seconds. Percentage mode scales the outgoing animation duration and yields zero mix time without a usable animation. With linear interpolation, 50 milliseconds into 200 gives a quarter of the blend.

`../rive-runtime/src/animation/state_machine_instance.cpp:240–253`

```cpp
void updateMix(StateMachineInstance* smi, float seconds)
{
  if (m_transition != nullptr && m_stateFrom != nullptr &&
      resolvedDuration() != 0)
  {
    auto mixTime = resolvedMixTime();
    if (mixTime == 0.0f)
    {
      m_mix = 1.0f;
    }
    else
    {
      m_mix = std::min(1.0f, std::max(0.0f, (m_mix + seconds / mixTime)));
    }
```

Do not automatically apply the old animation at 75 percent. The runtime applies a reset when needed, then the old contribution at its saved strength, then the new at its progressing strength. For a simple scalar, start at 20 and move a quarter of the distance toward 100. The result is 40. Starting instead at 15 after weakening the old pose gives 36.25. That difference produces a visible dip.

`../rive-runtime/src/animation/state_machine_instance.cpp:1121–1135`

```cpp
if (m_stateFrom != nullptr && m_mix < 1.0f)
{
  // Zero stays zero: elastic curves map 0 slightly above it.
  auto fromMix = interpolator != nullptr && m_mixFrom != 0.0f
                     ? interpolator->transform(m_mixFrom)
                     : m_mixFrom;
  m_stateFrom->apply(artboardInstance, fromMix);
}
if (m_currentState != nullptr)
{
  auto mix = interpolator != nullptr ? interpolator->transform(m_mix)
                                     : m_mix;
  m_currentState->apply(artboardInstance, mix);
  m_poseApplied = true;
}
```

An interrupted mix can already live in the reset values. Zeroing the old contribution avoids counting it twice. The explicit zero guard also protects against curves that move zero slightly.

`../rive-runtime/src/animation/state_machine_instance.cpp:1058–1059`

```cpp
// An interrupted mix's blend is already in the reset values.
m_mixFrom = !m_transitionCompleted && m_mix < 1.0f ? 0.0f : m_mix;
```

There is another mix **inside** a blend state. In one dimension, a speed of 4 between thresholds 2 and 10 covers two of eight units. The children receive weights 0.75 and 0.25. At parent strength 0.4 their scaled contributions are 0.30 and 0.10. These are application weights. Property evaluation order still matters. A direct blend starts from independent strengths. Inspect [timeline evaluation](09-animation.md) before porting the result.

`../rive-runtime/src/animation/blend_state_1d_instance.cpp:126–138`

```cpp
float mix, mixFrom;
auto toValue = m_To == nullptr ? 0.0f : m_To->blendAnimation()->value();
auto fromValue = m_From == nullptr ? 0.0f : m_From->blendAnimation()->value();

if (m_To == nullptr || m_From == nullptr || toValue == fromValue)
{
  mix = mixFrom = 1.0f;
}
else
{
  mix = (value - fromValue) / (toValue - fromValue);
  mixFrom = 1.0f - mix;
}
```

`../rive-runtime/include/rive/animation/blend_state_instance.hpp:97–109`

```cpp
void apply(ArtboardInstance* instance, float mix) override
{
  for (auto& animation : m_AnimationInstances)
  {
    float m = mix * animation.m_Mix;
    if (m == 0.0f)
    {
      continue;
    }
    animation.m_AnimationInstance.apply(m);
  }
  m_accumulator.flush();
}
```

## Three loops and why the game can sleep

On the normal ready path, advanceAndApply runs one timed advance. Pending focus and accessibility events run before the queued event batch. Data binds refresh, layers run in index order, pending writes flush, data bindings advance and classic inputs clear. The root artboard advances with nested work. Async readiness can defer this path. See [the frame walkthrough](07-frame.md).

`../rive-runtime/src/animation/state_machine_instance.cpp:6985–7005`

```cpp
if (newFrame)
{
  processFocusEvents();
  processSemanticEvents();
  applyEvents();
  m_needsAdvance = false;
}
// Poses re-apply when anything reached the artboard since the previous
// advance started (see StateMachineLayerInstance::isPoseInPlace).
const uint32_t poseSince = m_advanceChangeSerial;
m_advanceChangeSerial = m_artboardInstance->changeSerial();
updateDataBinds(false);
assert(m_layerWrites.get() == nullptr || !m_layerWrites.get()->hasPending());
for (size_t i = 0; i < m_layerCount; i++)
{
  if (m_layers[i].advance(this, seconds, newFrame, poseSince))
  {
    m_needsAdvance = true;
  }
}
flushLayerWrites();
```

**One layer can change several times.** After advancing playback, updating the mix and applying the pose, the layer searches and applies again after each win. It does not spend another frame of time for each arrow. Zero-duration A to B to A with permanent true conditions can spin. In this checkout the guard checks index 100 after application. Counting from zero, the warning follows the 101st successful change. Fix the cycle by consuming a pulse or changing a condition.

`../rive-runtime/src/animation/state_machine_instance.cpp:554–559`

```cpp
for (int i = 0; updateState(smi); i++)
{
  changedState = true;
  apply(smi);

  if (i == maxIterations)
```

**One event can cause another.** A report queues an event and delay for observation. A listener is code reacting to a report. If that code reports another event before its caller finishes, we have reentrancy. Changing the list while reading it risks invalidating the reader. The runtime snapshots both queues, clears the originals and then calls listeners. A second batch can run within this call. Later batches remain available to host inspection until the next applyEvents. This drain limits itself to 100 batches.

`../rive-runtime/src/animation/state_machine_instance.cpp:6611–6625`

```cpp
int maxIterations = 100;
int currentIteration = 0;
while ((reporting->reportedEvents.size() > 0 ||
        reporting->reportedListenerViewModels.size() > 0) &&
       currentIteration++ < maxIterations)
{
  updateDataBinds(false);
  // The reported/reporting split is load-bearing: notifying below can
  // re-enter reportEvent(), and those events must queue for the next
  // pass rather than mutate the batch being delivered.
  reporting->reportingEvents = reporting->reportedEvents;
  reporting->reportingListenerViewModels = reporting
                                               ->reportedListenerViewModels;
  reporting->reportedEvents.clear();
  reporting->reportedListenerViewModels.clear();
```

`../rive-runtime/src/animation/state_machine_instance.cpp:6626–6637`

```cpp
  if (currentIteration > 1)
  {
    // These were reported during the loop, so no host has seen them
    // yet; keep them visible until the next applyEvents.
    reporting->eventsAppliedDuringLoop.insert(
        reporting->eventsAppliedDuringLoop.end(),
        reporting->reportingEvents.begin(),
        reporting->reportingEvents.end());
  }
  this->notifyEventListeners(reporting->reportingEvents, nullptr);
  this->notifyListenerViewModels(reporting->reportingListenerViewModels);
}
```

**One pose can change what accepts focus.** Imagine a name field appearing as the menu opens. The system needs the new visibility before it decides where typing goes. Up to five outer update passes recompute properties, process pending focus and retry state changes. A change can cause another advance with zero seconds and newFrame false. The artboard also gets zero-time work. Clean component and layout flags allow an early break. A final focus pass disposes of unreachable requests.

`../rive-runtime/src/animation/state_machine_instance.cpp:7227–7246`

```cpp
// Advance all animations.
if (this->tryChangeState())
{
  this->advance(0.0f, false);
  keepGoing = true;
}

if (m_artboardInstance->advanceInternal(
        0.0f,
        AdvanceFlags::IsRoot | AdvanceFlags::Animate |
            AdvanceFlags::AdvanceNested))
{
  keepGoing = true;
}

if (!m_artboardInstance->hasDirt(ComponentDirt::Components) &&
    !m_artboardInstance->hasDirtyLayout())
{
  break;
}
```

A failed search can be cached outside the editor. Both transition groups must have dependable ways to signal changes. Waiting on an exit time or a pending bind prevents settling. A settled layer can still animate. Skipping pose work also requires a held pose. Changes invalidate search results through unsettleLayers. A port that sleeps on “no winner” alone can freeze a timed exit forever.

`../rive-runtime/src/animation/state_machine_instance.cpp:710–715`

```cpp
if (!m_waitingForExit && !smi->m_bindsPending &&
    isSettleSafe(m_anyStateInstance) && isSettleSafe(m_currentState))
{
  m_settled = true;
  smi->m_anySettled = true;
}
```

## Read three test oracles

An oracle says what result a test expects. These are assertions in the sibling suite. The independent exercise below runs only the selection code.

1. In state_machine_triggers.riv separate presses toggle between the two animation states. Log the state after each advance. A single final screenshot would hide both moves.

`../rive-runtime/tests/unit_tests/runtime/state_machine_test.cpp:516–529`

```cpp
auto triggerInstance = stateMachineInstance->getTrigger("Trigger 1");
REQUIRE(triggerInstance != nullptr);

triggerInstance->fire();
stateMachineInstance->advanceAndApply(0.1f);
auto currentLayerState = stateMachineInstance->layerState(0);

REQUIRE(currentLayerState == animationState2);

triggerInstance->fire();
stateMachineInstance->advanceAndApply(0.1f);
currentLayerState = stateMachineInstance->layerState(0);

REQUIRE(currentLayerState == animationState1);
```

2. In data_binding_test.riv the second layer enters left, then reaches right on an already pending pulse. A second zero-second frame stays at right. Only a fresh pulse reaches bottom.

`../rive-runtime/tests/unit_tests/runtime/view_model_change_window_test.cpp:74–85`

```cpp
  // Fired before the advance that enters `left`, and still taken there.
  fire->trigger();
  machine->advanceAndApply(0.0f);
  CHECK(layerStateName(machine.get(), 1) == "right");

  // One fire takes one transition: right -> bottom waits for the next one.
  machine->advanceAndApply(0.0f);
  CHECK(layerStateName(machine.get(), 1) == "right");
  fire->trigger();
  machine->advanceAndApply(0.0f);
  CHECK(layerStateName(machine.get(), 1) == "bottom");
}
```

3. In events_on_states.riv expect First on entry, silence one second later, Second then Third at two seconds and Fourth at three. This separates a two-second exit threshold from a one-second transition duration. Log event names immediately after each step.

`../rive-runtime/tests/unit_tests/runtime/state_machine_event_test.cpp:227–244`

```cpp
  REQUIRE(stateMachineInstance->reportedEventAt(0).event()->name() == "First");

  stateMachineInstance->advance(1.0f);
  // Exits after 2 seconds so 1 second in no events should've fired yet
  REQUIRE(stateMachineInstance->reportedEventCount() == 0);

  stateMachineInstance->advance(1.0f);
  // At 2 seconds 2 events should fire, one for exiting the state and for
  // taking the transition.
  REQUIRE(stateMachineInstance->reportedEventCount() == 2);
  REQUIRE(stateMachineInstance->reportedEventAt(0).event()->name() == "Second");
  REQUIRE(stateMachineInstance->reportedEventAt(1).event()->name() == "Third");

  stateMachineInstance->advance(1.0f);
  // Another second in the transition should complete
  REQUIRE(stateMachineInstance->reportedEventCount() == 1);
  REQUIRE(stateMachineInstance->reportedEventAt(0).event()->name() == "Fourth");
}
```

Inspect those fixtures locally from the remake root. Expect authored records here, including transition values. Only execution can confirm event delivery.

```sh
for fixture in state_machine_triggers data_binding_test events_on_states
do
  python3 design/inventory.py "../rive-runtime/tests/unit_tests/assets/$fixture.riv" |
    grep -E 'StateTransition |StateMachineLayer |StateMachineTrigger |Event '
done
```

## Challenge · catch a one-character porting error

Run this from the remake root with Python 3 and a C++17 compiler. It extracts the two selection methods from the sibling checkout. The small stand-ins supply known condition results, destinations and random draws. They also count how often a winner records consumption. This isolates selection from file parsing, real trigger bits, timing and rendering.

```sh
mkdir -p build
python3 - <<'PY'
from pathlib import Path
import subprocess
s = Path('../rive-runtime/src/animation/state_machine_instance.cpp').read_text().splitlines()
body = '\n'.join(s[871:962])
assert 'findRandomTransition' in body and 'findAllowedTransition' in body
pre = """
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
using namespace std;
enum class AllowTransition { no, waitingForExit, yes };
enum LayerStateFlags { Ordered=0, Random=1 };
struct StateMachineInstance {};
struct StateTransition {
  int target, weight;
  AllowTransition result;
  int chosen=0, evaluated=0;
  int stateTo(){return target;}
  int randomWeight(){return weight;}
  void evaluatedRandomWeight(int v){evaluated=v;}
  int evaluatedRandomWeight(){return evaluated;}
  AllowTransition allowed(void*,void*,void*){return result;}
  void useLayerInConditions(void*,void*){chosen++;}
};
struct StateInstance {
  vector<StateTransition*> edges;
  LayerStateFlags mode=Ordered;
  StateInstance* state(){return this;}
  size_t transitionCount(){return edges.size();}
  StateTransition* transition(size_t i){return edges[i];}
  LayerStateFlags flags(){return mode;}
};
struct Probe {
  bool m_waitingForExit=false;
  bool canChangeState(int id){return id!=1;}
  double roll=0;
  double randomValue(){return roll;}
"""
post = """
};
int main(){
  Probe p;
  StateTransition self{1,9,AllowTransition::yes};
  StateTransition early{2,9,AllowTransition::waitingForExit};
  StateTransition a{3,1,AllowTransition::yes}, b{4,3,AllowTransition::yes};
  StateInstance layer{{&self,&early,&a,&b}};
  auto pick=[&](){return p.findAllowedTransition(nullptr,&layer);};
  assert(pick()==&a && p.m_waitingForExit);
  layer.mode=Random;
  p.roll=.24;
  assert(pick()==&a);
  p.roll=.25;
  assert(pick()==&b);
  assert(!self.chosen && !early.chosen && a.chosen==2 && b.chosen==1);
  a.weight=b.weight=0;
  assert(!pick());
  puts("ordered 3, weighted 3 then 4, zero total none");
}
"""
exe = 'build/transition-probe'
subprocess.run(['c++','-std=c++17','-x','c++','-','-o',exe],
               input=pre+body+post,text=True,check=True)
subprocess.run([exe],check=True)
PY
```

Expect `ordered 3, weighted 3 then 4, zero total none`. Predict what breaks if the comparison includes equality. For a controlled failure insert this line after the body assignment in the command. Leave the sibling source intact.

```python
body = body.replace('transitionWeight > randomWeight', 'transitionWeight >= randomWeight')
```

**Answer.** At exactly one ticket the first candidate with weight one now wins, so the assertion expecting b fails. Worse, a draw of zero can select a rejected arrow whose evaluated weight is zero. Remove the mutation and rerun. A port can use these same draws as fixed test inputs. Record the source group, candidate index, rejection reason, layer, pulse receipt and mix progress. That trace tells you whether to fix priority, timing or pose application before touching the renderer.
