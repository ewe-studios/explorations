# Make a pass with a pencil

Draw a dot for the ball. Put a card marked 4 just to its left. Put card 2 about five squares left and five up from the dot. Put card 3 the same distance left and five down. You are about to run a small part of the game on paper.

Imagine pressing S. Move the ball halfway to card 2. **Who has the ball right now?** Nobody. **Whom do you control?** Four. **Who expects the ball?** Two. If you give all three jobs to one number, a defender can steal the ball and leave the control marker on the wrong child.

This lesson uses Sunbreak Park, the editable game. [The supplied game's recording](00-overview.md) lets us see a pass. Its pictures cannot reveal which numbers the author used.

## One picture, three jobs

A game remembers facts between pictures. We call those facts its state. A frame is one picture. An event is something that happens, such as pressing a key. A rule decides what to change. Drawing turns the changed facts into a picture.

| Moment | Owner | Selected player | Intended receiver |
|---|---:|---:|---:|
| Fresh user kickoff | 4 | 4 | 0 |
| Just after S | 0 | 4 | 2 |
| Halfway there | 0 | 4 | 2 |
| Clean catch | 2 | 2 | 2 |

Zero means no player in that role. After the catch, the receiver number stays in memory. A number can outlive its job. Check whether the ball is flying before using the number to predict a catch.

```mermaid
flowchart LR
    A[Four holds ball] --> B[Press S]
    B --> C[No holder during flight]
    C --> D{Opponent intercepts?}
    D -->|Yes| E[Opponent holds ball]
    D -->|No| F{Time left in flight?}
    F -->|Yes| C
    F -->|No| G[Two holds ball and gets control]
```

This diagram follows a normal kickoff pass in Quick Match. The game checks for an opponent before handing the ball to the receiver, even on the final step. Free Practice skips that check. A goalkeeper can reach a higher ball. These are rules the designer can tune. They give a lofted pass a reason to exist.

## Read a few lines without knowing a programming language

The game uses Luau, a language for writing rules. A name is a label for something you can use again. Here the letter g names one game's collection of facts. A dot means look inside that collection. A pair of parentheses calls a named action. A comma separates the things you give it.

```luau
local g=M.new()
M.key(g,83,true)
```

Read the first line as “make a fresh match and call it g here.” Local limits where that name works. A single equals sign stores the answer. The second line sends a key event. The number 83 is the code used here for S. True means down. False means released. The letter M stands for the Match module, a file of related actions. This example starts inside the match. The actual window first calls the menu action.

In Match.luau the key handler passes the same coordinates as a touch in the pass area. It checks teammates 2 through 4, skipping the holder. Higher scores win. The score is the player's horizontal position minus 0.15 times the distance to the ball. Cards 2 and 3 tie. The code replaces its choice only for a **greater** score, so 2 wins. Change the greater-than sign to greater-than-or-equal on paper. Now 3 wins. This tiny choice is why a repeatable test needs an exact starting formation.

## Find the landing time

The pitch is a grid. Call the sideways position x and the position toward the near sideline z. Negative x means left of center. Negative z means toward the far sideline. Height above grass is h. All three use the same imaginary ruler. The ball starts at x zero and z zero. The exact target is x −4.8 and z −5.

To find the straight path across a rectangle, square each side, add the squares and take the square root. Squaring means multiplying a number by itself. A square root asks which nonnegative number multiplied by itself gives the sum. This is the right triangle rule. It works because the grid directions meet at a right angle. Check it first on a three by four rectangle. Nine plus sixteen is twenty-five. The diagonal is five.

```text
4.8 × 4.8 + 5 × 5 = 48.04 square units
square root of 48.04 ≈ 6.93 units
6.93 units ÷ 26 units per second ≈ 0.267 seconds
```

The wavy equals sign means approximately. A normal pass travels at 26 units per second unless the trip would take less than 0.12 seconds. The game uses that minimum so a very short pass still takes time. At 60 pictures a second this pass lasts about 16 pictures. The rules measure seconds. A faster display can draw more pictures of the same trip.

## Make the ball rise and fall

Cut the trip into four equal parts. Let t be the fraction already traveled. At the start t is zero. Halfway it is 0.5. At the end it is one. Multiply the full change in x and z by this fraction and add the starting positions. This is linear interpolation, moving evenly between two values.

The ball's center sits 0.22 units above grass at each end. For this pass the extra lift is 0.45 times **4 × t × (1 − t)**. Work inside parentheses first. Why four? At halfway, half times half is one quarter. Multiplying by four makes the peak exactly one. At each end one factor becomes zero, so the ball lands at its starting height.

| Fraction traveled | x | z | Extra lift | Height |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0.22 |
| 0.25 | −1.2 | −1.25 | 0.3375 | 0.5575 |
| 0.50 | −2.4 | −2.5 | 0.45 | 0.67 |
| 0.75 | −3.6 | −3.75 | 0.3375 | 0.5575 |
| 1 | −4.8 | −5 | 0 | 0.22 |

[Try the pass calculator](../media/pass.html). Change the lift first. At which points does changing it make no difference? Try a defender right at the midpoint. The normal ball is below the outfield height limit of 1.2. A lob peaks at 3.22. In a real match the defender also moves and must be close enough at that instant. The calculator freezes the other players so you can isolate height.

## Make a leg move

A keyframe stores a value at a chosen time. Draw a knee bent at 20 degrees on the first page of a flipbook and 60 degrees on the fifth. If you choose equal steps, the three pages in between read 30, 40 and 50 degrees. Equal steps work for an angle in this small example. A planted shoe can still slide as the hip travels. The [rigging lesson](10a-rigging.md) shows how to work backward from the desired foot position.

A bone is a movable coordinate system. Mark the elbow on a paper upper arm. Tape a second strip there with a pin so it turns. Turn the shoulder. The elbow moves, even if the elbow angle stayed fixed. That is why the engine needs the parent's new position before it can place the child. A point near a joint can follow two bones. If one would move it four squares and the other zero, giving the first bone a quarter of the influence moves it one square. This weighted average helps the surface bend across the joint.

The flipbook and paper arm are teaching models. The supplied file uses stored keys for the PASS letters. The editable match sets a kick timer to 0.34 seconds, computes a swing from that timer, and sends it to a shader, a program that works on the picture. These two kinds of animation can share a screen. Follow [the timeline](09-animation.md) and [the player mesh](17-mesh.md) to see their different inputs.

## Follow the numbers into the picture

A byte is a small storage unit containing eight on or off choices called bits. Four bytes here hold one number with a fractional part. The game reserves 19 rows of four numbers. That costs 19 × 4 × 4 = 304 bytes. The row numbers start at zero. The first row holds the camera. The next row starts at byte 16. It stores x, height, z and the flash timer, in that order. Swapping height and z would put our halfway ball underground.

```mermaid
flowchart TD
    A[Match updates its facts] --> B[Park calls View to draw]
    B --> C[View calls Field]
    C --> D[Field packs 19 rows for the match]
    D --> E[Draw ground and players into a canvas]
    E --> F[Draw canvas image through Rive]
    F --> G[View draws marker and labels]
```

This is the ready-to-draw path. A missing field or images still loading can skip the canvas. The other controls may still appear. A canvas is a place to draw before putting an image on screen. A pixel is one little square of that image.

Freeze the camera at its starting position to check the arithmetic. The real camera follows play. The ball is farther away at the halfway point, so it looks smaller. The [camera calculation](19-effects.md) gives a scale of 38 divided by 40.5, about 0.9383. The denominator grows because the ball has gone 2.5 units away. On a 1280 by 720 picture, start at column 640 and row 415. Count columns rightward and rows downward.

```text
column = 640 − 2.4 × 60 × 0.9383 ≈ 505
row = 415 − (2.5 × 19 + 0.67 × 60) × 0.9383 ≈ 333
```

The 60 converts sideways motion and height to pixels. The 19 makes distance along the ground appear shorter from a sideline view. Both going away and rising move the ball upward in this view. Subtract both amounts. If you can predict the ball but its marker is wrong, compare camera values and units before editing the pass rule.

## Test the same pass in the engine

Run the commands from the folder containing scene.rml with the Rive command line tool installed. The test file below is a separate lesson. The commands run in a temporary shell and refuse to replace an existing lesson file. They remove the added copy on exit.

```sh
(
  set -e
  test ! -e OnePass.luau
  cp design/OnePass.luau .
  trap 'rm -f OnePass.luau' EXIT
  rive . --verify
  rive inspect . --summary
  rive . --test
)
```

Look for PASS_HALF followed by −2.4, 0.67, −2.5, about 0.26658 and 4. Those are the three coordinates, total flight duration and selected player. The test uses the real pass rule and reads the bytes prepared for drawing. It accepts an error smaller than 0.001 because fractional numbers can round slightly in four bytes. It then advances just beyond the catch to verify control changed. It cannot tell whether an image was displayed.

## Decide what is worth making faster

Imagine copying the entire player model for every child whenever the ball moves. One player vertex list uses 1,290,768 bytes. Eight copies would need 10,326,144 bytes. Instead Field creates one list and uses different numbered instances to place it. For play it requests sixteen copies in one indexed draw, eight bodies and eight flattened shadows. It still has to transform vertices and shade visible pixels. Sharing geometry saves storage and setup. It does not erase the cost of drawing.

**Key insight.** Test the cheapest explanation first. If the receiver is wrong, check the selection score. If the receiver is right but the ball sinks, check byte order. If the picture is right but slow, freeze the same pose and [measure the work](26-measure.md). At 60 pictures per second you have about 16.67 milliseconds per picture because one second has 1000 milliseconds. A single late picture can feel like a missed button. Check the slow frames as well as the middle one.
