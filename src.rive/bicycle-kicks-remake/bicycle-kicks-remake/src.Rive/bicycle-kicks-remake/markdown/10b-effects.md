# Time a kick effect from contact to the last pixel

Imagine a square sticker that stretches to 265 units across and only 6 high. Two frames later it measures 95 across and 127 high. These are the proportions the Strike animation gives a square. The abrupt change helps explain why a short cue can read clearly at speed. We can reconstruct that motion from the supplied file.

This chapter follows three decisions an effects designer makes. When does a burst begin? How does its shape change? How does its light combine with the picture underneath? The first example uses recorded asset values. The event, stroke and glow exercises use general facilities in the sibling `rive-runtime` checkout. They show how to build related two-dimensional effects.

## Read the impact poses as a sequence

Open `build/inventory.txt` at lines 225–264. The artboard called Impact poses contains a Node called Letter. The Strike animation keys four properties on object 2. The generated declarations in `include/rive/generated/node_base.hpp` lines 20–22 and `include/rive/generated/transform_component_base.hpp` lines 21–22 identify those properties.

```cpp
static const uint16_t scaleXPropertyKey = 16;
static const uint16_t scaleYPropertyKey = 17;
```

Keys 13 and 14 move the node horizontally and vertically. Multiplying a graphic's width by scale X and height by scale Y gives its new local dimensions, assuming no other transforms. A scale of 1 keeps the size. A scale of 0.06 keeps six parts out of a hundred. X increases to the right and Y increases downward. The table rounds small floating point differences.

| Frame | X | Y | Scale X | Scale Y | Size of a 100 by 100 sample |
|---:|---:|---:|---:|---:|---|
| 0 | −390 | 74 | 2.65 | 0.06 | 265 by 6 |
| 1 | −137 | 74 | 1.80 | 0.44 | 180 by 44 |
| 2 | 20 | −11 | 0.95 | 1.27 | 95 by 127 |
| 5 | −6 | 6 | 1.08 | 0.90 | 108 by 90 |
| 8 | 0 | 0 | 1 | 1 | 100 by 100 |
| 31 | −12 | 5 | 0.94 | 1.09 | 94 by 109 |
| 34 | 60 | 0 | 1.20 | 0.82 | 120 by 82 |
| 37 | 1132.5 | −99 | 3.15 | 0.055 | 315 by 5.5 |
| 38–42 | 1490 | −132 | 3.15 | 0.055 | 315 by 5.5 |

The node describes a transform. The test square illustrates that transform independently of any particular letter the script may draw. The scale ratio at frame zero is 2.65 divided by 0.06, about 44.17. Squashing a letter this far briefly turns the silhouette into a streak.

At 60 authored frames per second, frame 8 arrives after about 133 milliseconds. The resting pose lasts until frame 31, about 383 milliseconds later. Much of the clip gives the viewer time to read it. An effect with continuous extreme movement would sacrifice that pause.

## Know when to hold a pose

Strike sets `quantize` to 1. The player rounds the sample down to the previous whole frame before it searches for keys. At frame 34.9 it still uses frame 34. See `src/animation/linear_animation.cpp:443–449`. This rule also affects the final slide, even though that slide uses linear interpolation.

A missing interpolation field defaults to zero in `include/rive/generated/animation/interpolating_keyframe_base.hpp` line 23. At `src/animation/keyed_property.cpp` lines 188–209, an exact key time selects the new key. Between keys, this branch holds the preceding value.

```cpp
if (fromFrame->interpolationType() == 0)
{
  fromFrame->apply(object, pk, actualMix, context);
}
```

At frame 1 the vertical value therefore stays at 74. A linear estimate between frame 0 and frame 2 would incorrectly give 31.5. The early pose changes have a stepped quality even when the host renders twice per animation frame.

All four frame 34 keys specify interpolation type one. In `src/animation/keyframe_double.cpp` lines 76–91 the evaluator measures progress between the selected keys.

```cpp
float f = (currentTime - seconds()) / (nextDouble.seconds() - seconds());
```

If a custom interpolator exists it can shape the result. Without one the calculation is linear.

```cpp
frameValue = fromValue + (toValue - fromValue) * f;
```

At frame 37 horizontal motion has used three of four intervals. The calculation is 60 plus three quarters of 1430, giving 1132.5. The scale keys finish a frame earlier than the position keys. The lettering already forms its final streak while it continues to move.

A separate operation mixes the resulting value with a property already on the node. In `include/rive/animation/blend_accumulator.hpp` lines 20–28, a full mix returns the incoming value. A partial mix uses two contributions.

```cpp
float mixi = 1.0f - mix;
return current * mixi + value * mix;
```

For a current scale of 1 and an incoming scale of 3.15, a mix of 0.4 gives 1.86. Sampling the timeline earlier would also change position and any other animated properties. Reducing the influence of a sampled pose answers a different question. See [the timeline study](09-animation.md) for how an instance chooses the sample time.

```mermaid
flowchart TD
    A[Strike clip time] --> Q[Round down to whole frame]
    Q --> B[Find keys on each populated track]
    B -->|Past final key| J[Use last value]
    J --> H
    B --> C{Exact key time?}
    C -->|Yes| D[Use new key]
    C -->|No| E{Previous key holds?}
    E -->|Yes| F[Use previous value]
    E -->|No| G[Compute progress and interpolate]
    D --> H[Mix with current property]
    F --> H
    G --> H
    H --> I[Transform the artwork]
```

## Start one effect per contact

A boot can overlap the ball for several updates. Starting a new effect on every overlap can keep the cue stuck on frame zero. In an exercise, track when the overlap changes from false to true. Record one contact with the ball position, kick identity and time. Let the visual clip keep advancing after contact ends. This is a proposed design for a recreation. The supplied inventory does not describe the game's collision test.

Rive has several ways to report occurrences. For a listener action, `src/animation/listener_fire_event.cpp` lines 8–19 resolves a reference against the current artboard. It checks that the result is an event.

```cpp
auto coreEvent = stateMachineInstance->artboard()->resolve(eventId());
if (coreEvent == nullptr || !coreEvent->is<Event>())
{
  return;
}
stateMachineInstance->reportEvent(coreEvent->as<Event>());
```

For a callback, `src/event.cpp` lines 8–11 carries the delay into the report.

```cpp
void Event::trigger(const CallbackData& value)
{
  value.context()->reportEvent(this, value.delaySeconds());
}
```

In `src/animation/state_machine_instance.cpp` lines 7841–7845 the state machine wakes its row and queues the report.

```cpp
wakeRow();
ensureReporting().reportedEvents.push_back(EventReport(event, delaySeconds));
```

Lines 7854–7877 explain a subtle point for debugging. The count includes reports already applied during the loop and newly reported ones. Looking only at the pending vector can undercount. In `reportedEventAt`, applied reports come first. With two applied and one pending, index 2 gives the pending report. Index 3 gives a null event with zero delay. Without reporting storage the count is zero.

```cpp
return reporting->eventsAppliedDuringLoop.size() +
       reporting->reportedEvents.size();
```

An event reports an occurrence. The application or authored logic still needs to connect that occurrence to a visible change. Trace the consumer using [the input and event chapter](08-input.md). Reporting an event called Kick by itself would never select Strike.

The inventory at lines 25–40 includes audio assets named tap, kick, perfect, steal, save, goal, dash and select. These names show available sounds. They cannot prove the trigger times. For a conventional audio event, `src/audio_event.cpp` lines 9–55 checks the asset, source and engine. It combines two volume controls before playback.

```cpp
auto volume = audioAsset->volume() * artboard()->volume();
if (volume <= 0.0f)
{
  return;
}
```

The direct playback code requires a build with `WITH_RIVE_AUDIO`. It stops for a missing asset, source or engine. It asks the engine to start at its current audio frame. It sets a non-unit volume only if the engine returns a sound. An asset at 0.8 on an artboard at 0.5 produces 0.4. At lines 58–66 the event first reports through its base class. It plays directly only when the context does not provide playback. Watch for duplicate playback if a host also responds with its own sound.

```mermaid
sequenceDiagram
    participant S as Example simulation
    participant E as Effect controller
    participant A as Animation
    participant P as Paint
    S->>E: Contact begins at ball position
    E->>A: Start one clip at age zero
    E->>P: Place stroke at contact
    loop Each rendered frame
        S->>E: Elapsed time
        E->>A: Sample current age
        A->>P: Scale and reveal stroke
        P->>P: Composite over field
    end
    E->>P: Retire finished effect
```

## Reveal two curved speed lines

A stroke can appear to travel without moving its control points. A trim effect measures the path and keeps a selected interval along its length. A contour is one continuous part of that path. Draw one long arc of length 80 and one short arc of length 20.

In `src/shapes/paint/trim_path.cpp` lines 39–54 the runtime normalizes the offset and builds contour measurements when the list is empty.

```cpp
auto renderOffset = std::fmod(std::fmod(offset(), 1.0f) + 1.0f, 1.0f);
```

The double remainder turns minus 0.1 into approximately 0.9. That lets the reveal travel backward through zero. With offset zero, choose a start of 0.25 and end of 0.75. Sequential mode sums the lengths at lines 57–65.

```cpp
auto startLength = totalLength * (start() + renderOffset);
auto endLength = totalLength * (end() + renderOffset);
```

The visible range covers distances 25 through 75. It fits entirely inside the first arc. The second arc stays hidden. Synchronized mode at lines 158–164 computes distances separately for each arc.

```cpp
auto contourLength = contour->length();
auto startLength = contourLength * (start() + renderOffset);
auto endLength = contourLength * (end() + renderOffset);
```

For the 80-unit arc, multiply 80 by one quarter and three quarters. Now distances 20 through 60 appear on the first arc and 5 through 15 on the second. Both modes show 50 total units. Only one makes the arcs flash together. If a short stroke seems to start late, check the trim mode before changing the clock.

In both modes, reversed endpoints swap places. They do not reverse the direction of travel. Both modes cap the interval at one full length. With a single 100-unit contour, start 0.25, end 0.75 and offset 0.5, the interval runs from 75 to 125. The viewer sees distances 75–100 and 0–25. See lines 67–91 and 164–191.

## Give the line a soft edge

Feathering softens a painted edge. In `src/shapes/paint/feather.cpp` lines 34–37, inner feather requires a fill. An open stroked line cannot take that branch.

```cpp
return inner() && parent() != nullptr && parent()->is<Fill>();
```

The paint update at lines 39–54 guards against a missing render paint. A missing color or gradient can interrupt this path.

```cpp
if (renderPaint == nullptr)
  return;
renderPaint->feather(strength());
```

For a simple glow exercise, place a broader soft stroke under a narrow crisp stroke. Keep both on the same trim interval. Inspect them separately against a dark field. If only the broad stroke looks delayed, compare the contour lengths and animation start times.

## Combine light with the field

> **Key insight.** Timeline interpolation chooses a value over time. Animation mixing combines competing values on one property. Pixel blending combines colors at one screen position. A fault in one operation can survive changes to both others.

A pixel is one colored dot. Use three numbers for red, green and blue (RGB). Zero means none of that color and one means full intensity. Alpha measures opacity. Premultiplication multiplies each color by alpha before blending.

Consider a white flash at 25 percent opacity over opaque green with RGB components (0.1, 0.4, 0.2). In premultiplied form its source RGB is (0.25, 0.25, 0.25). Ordinary source-over adds that to 75 percent of the field. The result is (0.325, 0.55, 0.4). Use the same working color space throughout this arithmetic. These ideal values omit the small color adjustments for dithering that the shader applies before storage.

One implementation appears in `renderer/src/shaders/draw_depthstencil_path.glsl` lines 540–566. In the shader path that writes directly to a storage target, the code checks every component.

```glsl
if (any(notEqual(color, make_half4(.0))))
{
  PLS_STORE4F_UAV(@dstColorUav, blend_src_over(color, dstColorPremul));
}
```

The comment at lines 561–562 explains why alpha alone is insufficient. An additive paint can carry zero alpha and nonzero RGB. Adding (0.25, 0.25, 0.25) while preserving all the field gives (0.35, 0.65, 0.45). An early return on zero alpha would erase that contribution.

For a practical test, freeze the boot at contact using [the rigging exercise](10a-rigging.md). Advance just the cue through frames 0, 2, 8, 34 and 37. Compare a solid line, a soft line and the combined result. Then repeat in motion. This separates timing mistakes from color mistakes before adding the game's more elaborate [screen effects](19-effects.md).
