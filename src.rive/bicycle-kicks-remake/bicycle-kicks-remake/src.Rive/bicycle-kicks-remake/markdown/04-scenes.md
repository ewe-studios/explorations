# Read the film as an experiment

A camera cut changes what you can observe. A cut can hide a loading screen, a reset or an entire second match. Build a list of shots before you draw a state diagram. Each row below gives a time in seconds from the supplied movie. It describes one visible sample. Times between samples remain uncertain.

![The street and mode choices in the recording](../media/shot-1.5.jpg)

| Time | Visible evidence | Question for the implementation |
|---|---|---|
| 1.50 | Children walk past the shops above a strip of modes | Which objects move with the camera? |
| 3.00 | The view shows a match and a shooting prompt | Which input starts the simulation? |
| 4.50 | A player marker and key labels remain visible | Which position anchors each label? |
| 5.25 | A pass changes the relationship between the ball and player | When does control change? |
| 8.50 | The prompt asks for pressure | How does possession change the meaning of S? |
| 12.50 | The camera has moved close to a goal | What data survives a change in camera? |
| 19.00 | The pitch has night lighting | Which colors change on the same materials? |
| 22.50 | A close shot shows the net | Which geometry can obscure the ball? |
| 23.25 | Goal lettering covers the action | Which part of the effect has its own timeline? |
| 24.50 | The camera shows a celebration | When should a player regain control? |

```mermaid
flowchart LR
 A[Walk and select] -->|Film cut| B[Wide pitch]
 B --> C[Pass cue]
 C --> D[Press cue]
 D --> E[Goal close view]
 E -->|Later footage| F[Night play]
 F --> G[Net]
 G --> H[Goal graphic]
 H --> I[Jump]
```

This diagram describes the recording. An arrow means the right image appears later. The recording highlights Online before the first match. That edit supplies no connection log. A user could have selected another mode between takes. Keep this distinction when testing the [offline host](01-architecture.md).

## Find the surfaces in the file

An artboard is a named drawing space with its own contents. A film shot does not require a new artboard. Use the following commands in the project directory to identify the available spaces. The inventory program reads the type definitions beside this project. It prints a byte position, a type and the fields it found.

```sh
python3 design/inventory.py 81*.riv > build/inventory.txt
grep ' Artboard ' build/inventory.txt
grep ' ScriptedLayout ' build/inventory.txt
grep ' StateMachine ' build/inventory.txt
```

The main space has the same 16 to 9 proportions as the recording. A 1280 by 720 image can scale to 1920 by 1080 with one multiplier of 1.5. A pointer at 960 by 540 in that larger image maps back to 640 by 360. Subtract any margins around the displayed image before dividing.

```text
10029237 Artboard {'clip': 0, 'defaultStateMachineId': 0, 'viewModelId': 0, 'width': 1280.0, 'height': 720.0, 'styleId': 1, 'name': 'Bicycle Kicks'}
```

The following records locate a scripted component and a named state machine. A state machine keeps track of the active state and the conditions for switching. The component points to script asset 64. A name alone cannot tell you which part owns the score.

```text
10029447 ScriptedLayout {'scriptAssetId': 64, 'name': 'Bicycle Kicks', 'parentId': 4}
10029918 StateMachine {'name': 'Café Corner'}
```

The smaller spaces have useful proportions. Home modes measures 1160 by 76. Centering it inside the main width leaves 60 units on each side. That calculation offers a placement to test. The stored editor coordinates can lie outside the parent picture. They cannot establish the placement during playback.

```text
10030625 Artboard {'clip': 0, 'width': 760.0, 'height': 370.0, 'styleId': 1, 'x': 1320.0, 'name': 'Impact poses'}
10031022 Artboard {'clip': 0, 'width': 256.0, 'height': 144.0, 'styleId': 1, 'x': 1320.0, 'y': 415.0, 'name': 'Pass pennant'}
```

**Key insight.** Count clocks separately from pictures. One match can use a continuously moving camera, a short lettering animation and a slow celebration. Each clock can advance at a different rate while the viewer sees one picture.

## Reconstruct the impact rhythm

![Goal overlay in the supplied recording](../media/clip-23.25.jpg)

A keyframe is a stored value at a particular point in an animation. Start at byte 10030711. A node can hold a transform that moves its children. The animation chooses object 2 and then property 13. Use the generated transform definitions to identify the horizontal coordinate.

```text
10030711 Node {'name': 'Letter', 'parentId': 0}
10030723 LinearAnimation {'duration': 42, 'quantize': 1, 'name': 'Strike'}
10030738 KeyedObject {'objectId': 2}
10030742 KeyedProperty {'propertyKey': 13}
```

The first two changes move 253 and 157 units to the right. The letter crosses zero before it settles. This small trip past its destination is called overshoot. It creates an impression of weight even when the animation has no physical mass or spring.

```text
10030746 KeyFrameDouble {'value': -390.0}
10030753 KeyFrameDouble {'value': -137.0, 'frame': 1}
10030762 KeyFrameDouble {'value': 20.0, 'frame': 2}
10030771 KeyFrameDouble {'value': -6.0, 'frame': 5}
10030780 KeyFrameDouble {'frame': 8}
```

The missing horizontal value at frame 8 uses the type default, zero. The key still specifies a time. Retain that key. Dropping it would change the interval between frames 5 and 31. The late movement carries the letter past the full width of the main artboard in local units.

```text
10030784 KeyFrameDouble {'value': -12.0, 'frame': 31}
10030793 KeyFrameDouble {'value': 60.0, 'interpolationType': 1, 'frame': 34}
10030804 KeyFrameDouble {'value': 1490.0, 'frame': 38}
```

Look at the vertical channel at the same instants. A positive 74 becomes negative 11. A downward screen axis makes this motion travel up. Changing only the horizontal coordinate in a port loses the diagonal entrance.

```text
10030813 KeyedProperty {'propertyKey': 14}
10030817 KeyFrameDouble {'value': 74.0}
10030824 KeyFrameDouble {'value': -11.0, 'frame': 2}
10030833 KeyFrameDouble {'value': 6.0, 'frame': 5}
```

Three separate claims require three tests. The file contains this animation. The film shows impact lettering. Proving which function starts each letter requires a call trace from the running game. The [integration study](04b-integration.md) explains the boundary of the static evidence.

## Compare the pass cue

![Pass in the supplied recording](../media/clip-5.25.jpg)

The pass resource groups four characters in one text run. A run is a span of text with shared style. A range can change the appearance of part of a run. The last S occupies the interval from three to four when counting from zero.

```text
10031210 TextValueRun {'styleId': 3, 'text': 'PASS', 'name': 'Pass', 'parentId': 2}
10031509 TextModifierRange {'modifyFrom': 3.0, 'modifyTo': 4.0, 'strength': 0.0, 'typeValue': 1, 'falloffFrom': 3.0, 'falloffTo': 4.0, 'name': 'S two', 'parentId': 13}
```

Relay repeats a pulse across objects. Read the first three nonzero samples below as roughly 32 percent, full strength and 64 percent. The stored decimal values show the finite precision of a floating point number.

```text
10031581 KeyFrameDouble {'value': 0.3199999928474426, 'frame': 4}
10031590 KeyFrameDouble {'value': 1.0, 'frame': 6}
10031599 KeyFrameDouble {'value': 0.6399999856948853, 'interpolationType': 1, 'frame': 9}
10031610 KeyFrameDouble {'frame': 14}
```

The next pulse shifts six frames. A timeline frame is a numbered position on the animation ruler. A displayed picture can sample any position on that ruler. If a timeline advances at 60 frames per second, that shift lasts 100 milliseconds. A host can change the speed. Preserve the six frame relationship when testing at another refresh rate.

```text
10031625 KeyFrameDouble {'value': 0.3199999928474426, 'frame': 10}
10031634 KeyFrameDouble {'value': 1.0, 'frame': 12}
10031643 KeyFrameDouble {'value': 0.6399999856948853, 'interpolationType': 1, 'frame': 15}
```

```mermaid
flowchart TD
 A[Recorded pass] --> B[Visible cue]
 C[Pass pennant] --> D[Text run]
 D --> E[Four character ranges]
 F[Relay] --> G[Timed strengths]
 G --> E
 E --> H[Possible rendered cue]
 H --> I[Compare shape and timing]
 B --> I
```

## Test an alternative explanation

![Defensive hint in the supplied recording](../media/clip-8.5.jpg)

The S label changes with possession. One possible implementation routes the key by owner. Another activates different input listeners when a player changes role. Both can produce the same label. A better experiment holds S across the turnover. Record the key down, the first touch by the new owner and the key release. Look for an unintended immediate return pass. The [editable controls](22-controls.md) process a fresh press separately from a held pursuit. Try the same sequence in each host.

Inspect the street with the same discipline. A moving window can belong to a flat picture or a building. Track its edge against a nearby tree over several frames. Compare the motion with the geometry and camera math in [the street study](04a-street.md). Then change the speed in [the editable reconstruction](05-rebuild.md) and predict the resulting shift before rendering.

## Keep the pulse steady across displays

At a timeline rate of 60, the six-frame delay occupies a tenth of a second. On a 120 Hz display this is twelve refreshes. On a 30 Hz display it is three. If an effect increments its frame counter once per display refresh, those same six counts last 50 or 200 milliseconds. The error survives even if the poses look perfect in screenshots. Accumulate elapsed seconds and sample the authored timeline at elapsed seconds times 60. To trigger a sound once, test whether the previous time was below the cue and the new time reached or passed it. An equality check can skip a cue between two samples.
