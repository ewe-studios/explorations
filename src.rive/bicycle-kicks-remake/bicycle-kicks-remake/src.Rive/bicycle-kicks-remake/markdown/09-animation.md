# Calculate the pose of the PASS text at any frame

The game stores four short animation tracks that make the letters in PASS move in sequence. A track controls one number for one letter range. The number controls how much translation, scale and rotation apply to that letter. We can calculate the result at a chosen time without guessing how the script decides to show the cue.

Imagine a flipbook with a separate page number for each drawing. Count the first page as frame zero. At frame 6 the P jumps up. At frame 12 the A takes its turn. A strength of zero leaves the letter alone. A strength of one gives it the full movement.

See [the game scenes](04-scenes.md) for the cue in play. See [the frame loop](07-frame.md) for the clock that drives playback. The sibling `rive-runtime` directory contains the C++ files in this chapter. The game record references use `build/inventory.txt`.

## Start with the authored data

A timeline lists changes over time. A keyframe stores a time and a value. An animation instance supplies a current time and playback direction to that timeline. Two instances can share the same timeline and still have different positions.

The inventory at lines 146–149 gives the scripted layout three artboard inputs. The child artboards contain different types of motion.

| Script input | Artboard | Animation | Authored duration | Behavior at the default speed |
|---|---|---|---:|---|
| `menuRig` | Home modes | Stack | 1 frame | A short change of layout value |
| `letterRig` | Impact poses | Strike | 42 frames | One pass lasting 0.7 seconds |
| `passRig` | Pass pennant | Relay | 48 frames | Repeats every 0.8 seconds |

The underlying records are at lines 208–224, 225–264 and 265–308. Check the defaults with these commands.

```sh
rive schema LinearAnimation
rive schema KeyFrameDouble
rive schema TextModifierRange
rive schema TextModifierGroup
rive schema Node
```

Both Strike and Relay set `quantize` to 1. Stack leaves it off. Stack changes object 1, the Mode flow style, from value 2 at frame zero to 0 at frame one. The second key omits its value. See `include/rive/generated/animation/keyframe_uint_base.hpp:20` for the zero default. The property number comes from `include/rive/generated/layout/layout_component_style_base.hpp`.

```cpp
static const uint16_t flexDirectionValuePropertyKey = 598;
```

A missing rate means 60 frames per second in this schema. The default speed is 1. A missing loop value means one pass. The default key interpolation is hold. In `src/animation/keyframe.cpp:10`, the runtime converts a frame number into seconds.

```cpp
void KeyFrame::computeSeconds(int fps) { m_seconds = frame() / (float)fps; }
```

The rate defines the timeline grid. A monitor can present images more or less frequently than this grid. In a slow frame the script can move past several authored keys before it draws again.

## Distinguish playback from sampling

The time stored on an instance can advance smoothly. A quantized animation chooses a discrete time when it applies its values. In `src/animation/linear_animation_instance.cpp:295–318`, the instance first scales the incoming seconds.

```cpp
float deltaSeconds = elapsedSeconds * animation.speed() * m_direction;
```

If the delta is zero, the method clears its loop indicator and returns false. For a moving instance, it increments total time by the absolute delta. The playback time itself moves in the signed direction. At lines 317–327 the runtime can report callbacks across the interval between the old and the new times.

The playback range comes from the enabled work area or the whole animation. Lines 330–387 choose a new time at the end of the range. In a forward loop the calculation retains the remainder.

```cpp
auto deltaFrames = deltaSeconds * fps;
auto remainder = std::fmod(frames - start, (float)range);
auto spilledFramesRatio = remainder / deltaFrames;
m_spilledTime = spilledFramesRatio * elapsedSeconds;
frames = start + remainder;
```

Here `fps` means frames per second. The function `std::fmod` gives the remainder after division. A loop wraps at the end itself. A one-shot needs to pass the end before it counts an overrun. For a reverse loop at or below the start, the runtime subtracts the remaining distance from the end. With a reporter, it checks callbacks again over the wrapped interval (lines 386–419).

For Relay, take a position at frame 47 and a step of three frames. The unwrapped position reaches 50. The remainder after 48 is two. At normal speed the input step took 0.05 seconds. The part after the wrap is two thirds of that step, about 0.0333 seconds.

A one-shot animation instead clamps when it crosses the end. A ping-pong animation reflects the position and changes direction. In `src/animation/linear_animation_instance.cpp:420–442` a zero or negative range has a separate exit. Without that test, reflecting across a range of zero could repeat indefinitely.

When applying values, the runtime makes sure the timeline data exists. The following code at `src/animation/linear_animation.cpp:443–449` controls the discrete time grid.

```cpp
ensureDecoded();
if (quantize())
{
    float ffps = (float)fps();
    time = std::floor(time * ffps) / ffps;
}
```

At 0.191 seconds, the continuous frame position is 11.46. Quantization selects frame 11. The next key search uses 11 divided by 60 seconds. No rounding to the nearest key occurs here.

## Locate the object, then the value

The runtime resolves a keyed object on the target artboard. A property number is meaningful in the context of that object. At `src/animation/keyed_object.cpp:140–159`, a missing object ends the work for that track.

```cpp
Core* object = artboard->resolve(objectId());
if (object == nullptr)
{
    return;
}
```

The runtime skips callback properties in the normal value pass. The callback reporter deals with crossed times separately. For an ordinary property, `src/animation/keyed_property.cpp:157–215` checks that keys exist. It looks for a nearby index in sorted time order and chooses an operation.

```mermaid
flowchart TD
    A["Sample a property at time t"] --> B{"Any keys?"}
    B -->|No| X["Return without a write"]
    B -->|Yes| C{"Index is zero?"}
    C -->|Yes| D["Apply first key"]
    C -->|No| E{"Index after final key?"}
    E -->|Yes| F["Apply last key"]
    E -->|No| G{"Time equals upper key time?"}
    G -->|Yes| H["Apply upper key"]
    G -->|No| I{"Lower key uses hold?"}
    I -->|Yes| J["Apply lower key"]
    I -->|No| K["Interpolate lower to upper"]
```

The index is a position in the list of keys. It is separate from the frame number. In `src/animation/keyed_property.cpp:33–65`, `closestFrameIndex` checks the middle key and discards half the search range each time. Between keys it returns the insertion position. For P the frames are 0, 4, 6, 9 and 14. Frame 11 belongs before 14 at list position 4, counting from zero. Its lower neighbor is 9.

The decision at lines 196–199 uses the outgoing setting of the lower key.

```cpp
if (fromFrame->interpolationType() == 0)
{
    fromFrame->apply(object, pk, actualMix, context);
}
```

**Key insight.** A linear key at frame 9 does not smooth the approach from frame 6. It controls the departure from frame 9. This distinction preserves the abrupt lift and the slower release of each letter.

The numeric path at `src/animation/keyframe_double.cpp:68–100` reads both effective values. A bound key can supply a value from an instance-specific holder at lines 40–50. Otherwise the runtime uses the stored value. Despite the class name, the runtime uses 32-bit floating-point arithmetic.

```cpp
float f = (currentTime - seconds()) / (nextDouble.seconds() - seconds());
```

A selected interpolator can transform the value. Without a custom interpolator, the linear branch at line 90 uses the following expression.

```cpp
frameValue = fromValue + (toValue - fromValue) * f;
```

## Work through Relay at frame 11

The artboard holds one text run with four characters. The modifier groups at `build/inventory.txt:267–279` each select one character by unit index. Property 334 is `strength` in `include/rive/generated/text/text_modifier_range_base.hpp:23`. The four sets of keys appear at inventory lines 281–308.

| Letter | Object | First nonzero key | Full strength | Start of linear release | End of release |
|---|---:|---:|---:|---:|---:|
| P | 8 | 4 | 6 | 9 | 14 |
| A | 10 | 10 | 12 | 15 | 20 |
| First S | 12 | 16 | 18 | 21 | 26 |
| Last S | 14 | 22 | 24 | 27 | 32 |

Each range starts at zero. The next values are approximately 0.32, 1, 0.64 and 0. At frame 11 the P is two frames into a five-frame release. Its fraction is 2 divided by 5. Its strength is 0.64 plus (0 minus 0.64) times 0.4. The result is 0.384. The A still holds 0.32. Both S letters remain at zero.

At `src/text/text_modifier_range.cpp:152–164`, the runtime samples the middle of each unit. A unit is one character in this example.

```cpp
float c = strength() * coverageAt(unitIndex + 0.5f);
```

Assume complete coverage of the P and no overlapping modifier. Its group has vertical displacement −11, horizontal scale 0.96, vertical scale 1.11 and rotation approximately −0.104 radians. A radian measures an angle. A half turn is about 3.14 radians. In `include/rive/text/text_modifier_flags.hpp`, flags 4, 8 and 16 enable translation, rotation and scale. Their sum is 28.

At `src/text/text_modifier_group.cpp:207–225`, the transform uses the following scale calculation.

```cpp
float iamount = 1.0f - amount;
parts.scaleX(iamount + scaleX() * amount);
parts.scaleY(iamount + scaleY() * amount);
```

The P moves up by 4.224 units. Its horizontal scale becomes 0.98464 and its vertical scale becomes 1.04224. The group adds approximately −0.039936 radians of rotation. At lines 225–233 the runtime composes this change with the glyph's existing transform. These are local changes. The host can still scale or move the complete pennant.

## Mix a sample into an existing pose

Interpolation answers which value belongs to a time. Mixing answers how much of that value to use. For example, a P with sampled strength 0.384 can contribute only part of its motion during a transition.

The helper at `include/rive/animation/blend_accumulator.hpp:20–28` uses the current property as the starting point.

```cpp
inline float mixKeyedDouble(float current, float value, float mix)
{
  if (mix == 1.0f)
  {
    return value;
  }
  float mixi = 1.0f - mix;
  return current * mixi + value * mix;
}
```

With a current value of 0.2 and a mix of 0.25, the result is 0.246. This example illustrates a possible mix. It is not a measured transition in the supplied game.

At `src/animation/blend_accumulator.cpp:310–337` the accumulator can store intermediate values and record changes. A missing tracked value on a layer returns false. At `src/animation/keyframe_double.cpp:53–65,93–99`, the caller then writes through the direct property path. A property host that overrides keyed interpolation forces a mix of 1 in `src/animation/keyed_property.cpp:170–175`.

A state transition can control the weight. In `src/animation/state_machine_instance.cpp:241–254` the runtime adds elapsed seconds divided by transition time. It limits the result to the interval from zero to one. A zero mix time gives full weight at once. Lines 1121–1134 apply the previous state first where applicable. The current state follows with its own weight. A transition interpolator can modify those weights.

## Select a pose from a script or a parent

An artboard input gives a script access to another artboard. It does not prove the presence of a nested timeline object. The export supplies `letterRig` and `passRig` as script inputs. The module also contains `animation_set_time` at `build/names.txt:119129`. We cannot infer the exact call sequence from that name.

The host operation at `src/wasm/wasm_scripting_vm.cpp:10361–10384` accepts seconds, frames or a fraction of duration. A missing animation handle returns without a write. The valid path converts the selected unit to seconds and applies the result.

```cpp
host->animation->time(
      host->animation->animation()->globalToLocalSeconds(seconds));
host->animation->apply();
```

At `src/animation/linear_animation.cpp:535–548`, a looping animation uses positive modulus. For a complete Relay loop, a normalized time of 1 maps to its start. For Strike at frame 36, the authored horizontal keys at frames 34 and 38 are 60 and 1490. Linear sampling halfway gives 775. Strike supplies a transform on a node named Letter. The inventory does not specify which graphic the script places there at that instant.

```mermaid
flowchart TD
    A["Script selects a time"] --> B["Convert frames or fraction to seconds"]
    B --> C["Map global seconds into local time"]
    C --> G["Apply the selected pose"]
    D["Remap changes or initializes"] --> L["Multiply by duration and map to local seconds"]
    L --> M["Store time until advance calls applyPose"]
    M --> H{"Mix is nonzero?"}
    E{"Simple child playing?"} -->|Yes| F["Advance by elapsed seconds times speed"]
    E -->|No| H
    F --> H
    H -->|Yes| G
    H -->|No| I["Skip the pose write"]
    G --> J["Sample properties on the target artboard"]
```

The diagram assumes valid animation instances. A remap uses a fraction of the duration. For example, 0.5 selects frame 24 of Relay. In `src/animation/nested_linear_animation.cpp:23–30`, both a missing instance and zero mix prevent the remap write.

```cpp
if (m_AnimationInstance != nullptr && mix() != 0.0f)
{
  m_AnimationInstance->apply(mix());
}
```

In `src/animation/nested_simple_animation.cpp:6–22`, an authored child can apply a paused pose at a nonzero mix. Its playing flag controls time advancement. A remapped child instead sets the time when its parent changes the remap value. See `src/animation/nested_remap_animation.cpp:6–27`. A nested state machine delegates its own change processing through `src/animation/nested_state_machine.cpp:17–47`. It can share the parent's focus manager.

Continue to [asset ownership](10-resources.md), [bone transforms](10a-rigging.md) or [effects and interpolation](10b-effects.md).
