# How eight players reach one screen

A game stores a changing description of a world. It reads an action, changes that description and draws a picture. The picture is a frame. A second later, the game has usually repeated the process many times. You can understand most of Bicycle Kicks by asking which information survives each frame.

![The supplied clip at 4.5 seconds shows the active player, a pass cue and the controls](../media/reference.jpg)

Look near the bottom of the recording. A yellow ring identifies the controlled player. The player can run toward the far goal while the controls stay at the bottom. This contrast gives us our first useful division. The player has a position in the world. The control strip has a position on the screen. The camera converts between them.

## Choose the right artifact

There are five ways to inspect a match here. They answer different questions. Run all commands from the game directory. The [next chapter](01-architecture.md) identifies the records inside the supplied file.

| Question | Artifact | Evidence it provides |
|---|---|---|
| What appeared on the screen? | The supplied 27.5 second video | Poses, camera cuts, score, labels and effects in a recording |
| What was delivered to a player? | The 10,031,746 byte game export | Compiled code, artboards, typed assets and shader programs |
| What can I change and run? | The project root | Editable match rules, geometry, controls and a separate renderer |
| Can I play the supplied file locally? | The offline subdirectory | A host for the original file, with input forwarding |
| Does another renderer understand the same scene? | The Rust exercise | A color image drawn from the same mesh, shader and frame data |

The other supplied binary has a name that begins with `realm_feed`. It contains names for comments, profiles, a library and a disc cover. Those controls belong to the surrounding service. The file with a long hexadecimal name holds the football game.

The command line tool opens a window and rebuilds when you save. Choose one project at a time. The game and its host have separate project files.

```sh
# From the directory with scene.rml and rive.yaml
rive .
# In a separate invocation, play the supplied export
rive offline
```

The first command starts Sunbreak Park. Press Enter for Quick Match. Use the arrow keys to run. Press S to pass. Hold D and release it to shoot. Use B for a bicycle kick. Press Space during a change of direction. On defense, hold S to press. Press C to select the nearest outfield teammate. Press N for night lighting.

The second command starts a host with a link to the supplied binary. Keep the original file in place. A link stores a path. Moving only the host breaks that path. Choose a local mode for offline play. An online menu item cannot establish service availability.

## Follow one touch

The editable match stores an index for the player who has the ball. A player index starts at one. A value of zero means that the ball is in flight or the match has just scored. Separate fields store the controlled player and the last kicker. See `Match.luau`, functions `M.reset`, `kick` and `take`.

```luau
g.owner=if side==1 then 4 else 8
g.active=4
g.x,g.z,g.h=0,0,0.22
```

At the user kickoff in Quick Match, player four controls the ball. When the player passes, the simulation records the receiver and the release point. The ball travels for a short time. Each simulation step can find a defender near it. A successful interception changes the owner before the intended receiver can take possession.

```mermaid
flowchart LR
  A[Player 4 has the ball] --> B[Press S]
  B --> C[Ball in flight]
  C --> D{Defender reaches it?}
  D -->|Yes| E[Defender takes possession]
  D -->|No| F{Flight complete?}
  F -->|No| C
  F -->|Yes| G[Receiver takes possession]
```

You can test this without a window. Tests create a new match, send an input and advance its clock. They can detect an early steal. They cannot determine if the player's foot looks convincing. See `Checks.luau` and [the testing chapter](25-testing.md).

```sh
rive . --verify
rive inspect . --summary
rive . --test
rive offline --verify
rive inspect offline --summary
rive offline --test
```

Verification catches project and script errors. It does not guarantee the graphics device can create a pipeline. Inspection checks which scene objects exist. A test checks a selected outcome. On this machine the separate Metal probe found zero devices in the restricted process. The system reported a Metal-capable Apple M5. After access changed, the same Mac rendered both projects. See [the paired hardware run](26-measure.md).

## Why a vector engine can show a three-dimensional park

A vector path describes a contour with points and curves. A mesh describes a surface with triangles. An image stores a rectangular grid of colors. These three representations can occupy one frame. They need a common destination and a rule for which marks cover earlier marks.

A graphics processing unit runs small programs called shaders. A vertex shader moves the corners of each triangle. A fragment shader calculates the color at each covered sample. For this scene a depth buffer stores a comparison value at each sample. A closer opaque surface can replace a farther one. The value need not be a distance in meters. This allows a post to hide a player behind it.

Rive gives a script a canvas. The script records graphics commands there. The canvas then exposes an image. The ordinary Rive renderer can combine this image with paths and text. In `Field.luau`, the last two calls of `F.draw` make that boundary visible.

```luau
pass:finish()
r:drawImage(f.target.image,ImageSampler('clamp','clamp','bilinear'),'srcOver',1)
```

```mermaid
flowchart TD
  A[Match positions and poses] --> B[304 bytes of match settings]
  C[Meshes and painted park] --> D[Depth-tested triangle rendering]
  B --> D
  D --> E[Canvas image]
  E --> F[Rive renderer]
  G[Text and vector cues] --> F
  F --> H[Displayed frame]
```

**Key insight.** A single canvas image can stand for many triangles. Counting top-level Rive objects gives a poor estimate of scene complexity. The same issue applies to performance. A small number of drawing commands can still shade millions of samples.

## Use the evidence in order

Read [the file map](01-architecture.md) before the [runtime](02-runtime.md). The map shows what exists. The runtime shows how it can execute. The [shader analysis](03-shaders.md) explains how a vertex moves. The [recording](04-scenes.md) establishes what a viewer sees. The executable contains compiled instructions. It does not provide the authored gameplay source. We label the editable reconstruction separately throughout.

## Why does the crowd look enormous?

Freeze the [kickoff](../media/day.png). A world unit is one step on the game's imaginary measuring grid. At the center of this camera, a vertical unit occupies 60 pixels. A painted figure has no position on that grid. Its size depends on how large we draw the whole background image.

Try a toy example. Let a player stand two units tall and let a seated spectator fill one eighth of the picture's height. Aim for a spectator less than half as tall as the player in this shot. This is an art direction choice. At the previous settings the player occupied 108 pixels and the spectator 64.5. With a 408 pixel backdrop and the new camera, those numbers become 120 and 51. The ratio falls from 60 percent to 43 percent. Slowing the pan alone could never repair a frozen picture.

Now hold both subjects still and move the camera one unit right. The player at center depth moves 60 pixels left. The shader shifts its lookup into the painting by .006 of its width. To see the same tree again, move left by .006 times 1224 pixels, about seven pixels. If the tree moves right, inspect the sign of the offset. If it moves left faster than the player, inspect the multiplier. Stay away from the reflected ends of the picture for this test. Reflection fills uncovered edges but reverses motion there.

Reset the camera and double the zoom without panning. The player doubles in size. The painterly layer grows by 34 percent because the shader applies just .34 of the extra zoom. Real lenses would magnify both equally. This deliberate cheat keeps the crowd small during a close shot. [Work through the projection](19-effects.md) to see where the two layers meet.

## Why does a button leak into the border?

Consider an 800 by 600 window. The scene fits at 800 by 450, leaving 75 pixels above and below. A label sliding in from above may occupy scene row −40. That still lands at window row 50. Fitting alone leaves those pixels visible. Clipping the scene after applying its transform removes them. Clipping cannot rescue a long word inside a narrow button. That requires measuring the text before drawing.

```sh
python3 design/verify_hud.py
```

Run from the project root with the HarfBuzz command line tool hb-shape installed. It measures the ink of each glyph after positioning it. The shot control needs roughly 112.9 pixels. A 111 pixel budget means scaling both axes by about .983. Try a 90 pixel budget in the calculation. The same letters will shrink to about 80 percent. If that becomes illegible, shorten the label or widen its control. The script estimates ink using local fonts. The [runtime text chapter](14-text.md) explains what to inspect on a live screen.
