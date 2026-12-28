# A football game from input to pixels

**Play and study the native game.** Follow [the move from Rive to Rust](41-native-port.md), [the dribble and bicycle kick](42-native-game.md), [the GPU data layout](43-native-gpu.md), [window sizing and sound](44-native-hud.md), [the Metal measurements](45-native-cost.md) and [the reproducible workload](46-native-lab.md).

**Start with paper and a pencil.** [Follow one pass](00a-one-pass.md) before installing anything. Read through the halfway point. Then [try changing its height](../media/pass.html). Predict who gets the ball and why. Use [the code and math guide](00b-reading-code.md) for symbols, angles, colors and timing.

**Already building games?** Start with [the packed frame](16-wgpu.md), [compare two ways of bending a surface](10a-rigging.md) and [check the slowest frames](26-measure.md). Before optimizing, identify which side of the draw call owns the data, which changes require new work and what a failed attempt must undo. [Check the source review](27-review.md) for the boundaries of the evidence.

Look at the [recording at 4.5 seconds](../media/reference.jpg). A player runs across the pitch while the buttons stay fixed. Use that observation to divide the picture into a world and an interface. The world contains the pitch, people and ball. The interface adds controls and information over the view. The [shader study](03-shaders.md) tests this interpretation against the export.

[Watch the rendered walk from daylight to night](../media/street.mp4). The clips show the graphics layer before the menu draws. [Watch the run, kick and celebration](../media/match.mp4). Both use an offline mix of the game events.

## Inside the native runtime

Take the same symptom through six different checks. A player taps a button but the badge above a teammate stays still. Each row identifies one place to look and a result that tells you where to go next.

| Question | Check | Prediction |
|---|---|---|
| Does movement reach the badge? | [Component dependencies](35-runtime-core.md) | The parent updates before the child reads its world position. |
| Did the press choose an action? | [State machines](36-runtime-state.md) | Two layers can use one trigger. Changing a comparison can change the winner. |
| Which value wins? | [Data binding](37-runtime-binding.md) | Reversing the primary direction need not reverse the order of reconciliation. |
| Did the content move under a stationary window? | [Layout and scrolling](38-runtime-layout.md) | The viewport and the content can have different widths. |
| Was that frame actually requested? | [Command queue](39-runtime-queue.md) | A newer draw request with the same key can replace a pending one. |
| Did movement produce ink? | [Run the native experiment](40-native-lab.md) | At frame 36 the letter moves to about 775 while the path count stays zero. |

For the entire route start at [file import](02-runtime.md), follow [one live instance](32-artboard-instance.md) and finish with [paths on the GPU](11-vector.md). The badge scenario is a debugging exercise. Check [the scene evidence](04-scenes.md) before attributing any particular implementation to the supplied game.

## Learn to check an answer for yourself

Open [the offline runtime reference](../media/atlas/index.html). Choose **Game file records** and type Strike. Look for duration 42. Why can the game use 60 frames per second if the file does not say 60 there? [Decode all fifteen bytes](34-stored-values.md) to find out. Next choose **Game imports** and look for node_bounds. [Trace its answer across two memories](33-host-calls.md).

The reference opens locally and needs the entire media/atlas folder. Game imports shows only the supplied game's requests. Full host contract includes operations the game never imports. Source files and Source symbols cover the local engine, rendering and browser trees, the editable game and two Rust source versions. Public and private paths can share a name. Use the file, receiver and line to distinguish them.

## First run

Use the Rive command line tool in a terminal with access to the graphics device. This study used version 1.16.0. Open the directory containing scene.rml. Check the version and run the preview. The dot means the current directory.

```sh
rive --version
rive .
```

Look for the three children walking along a street. Press Enter for Quick Match. The screen should change to a pitch with two scores at zero. Move with the arrows and press S. Watch the ball cross to a teammate and the selection move to the receiver. Hold S to chase an opponent who has the ball. Escape returns to the street. Press Right then Enter for Free Practice. Use N to change the lighting. Close the preview window or press Control C in its terminal to stop it.

```mermaid
flowchart LR
 A[Street] -->|Enter| B[Quick Match]
 A -->|Right then Enter| C[Free Practice]
 B -->|Escape| A
 C -->|Escape| A
```

The second project hosts the supplied game. Run this command from the same parent directory. Follow its own prompts. The controls above describe the editable game. Keep the file and the relative link together.

```sh
rive offline
```

```text
bicycle-kicks-remake/
  scene.rml
  81d175dcbcba3b321f014efdd2a4a13ff7d2ed97c809503e5df8c8fecddccd63.riv
  offline/
    scene.rml
    game.bin  ->  the file one level above
```

The offline test checks the embedded file length. Live playback needs a working graphics context. On the Apple M5 we captured [the original title](../media/later.png), sent Enter and captured [the walking menu](../media/after-enter.png). Compare [the remake](../media/bicycle-kicks-remake.png). You can inspect the stills, diagrams and source walkthroughs without starting either game.

## How to read a diagram or example

A box names a step or a thing. Follow an arrow in its direction. In a diagram of decisions, a diamond asks a question. Follow only the answer that applies. In a conversation between columns, read from the top down. Each arrow carries a request or reply. In a drawing of stored data, an arrow can mean “refers to” without making a call. The words next to the diagram tell you which kind it is.

A short piece of code often shows one step inside a larger program. Run only the blocks that the chapter introduces as exercises or commands. A path such as Match.luau followed by a colon and two numbers names the file and the first and last lines. Two dots followed by a slash move up one folder. A command beginning with rive uses the installed Rive tool. Python and Node run the calculation and browser-code exercises. The [command reference](../media/cli.txt) is a copy of local help. Reading it changes nothing.

## Reading route

A frame is one picture in a sequence. A runtime is the software that loads the file, advances its state and draws frames. Rust is only necessary to build the independent graphics experiment.

1. Start with [the overview](00-overview.md) and [file architecture](01-architecture.md). Learn to locate one asset and distinguish the original from the editable work.
2. Follow [execution](02-runtime.md), [shaders](03-shaders.md) and [the recorded scenes](04-scenes.md). Separate visible actions from causes.
3. Inspect [the town and props](04a-street.md), [the menu transition](04b-integration.md) and [the rebuild](05-rebuild.md). Predict where a lamp appears after a step.
4. Trace [the browser host](06-web-host.md), [one frame](07-frame.md), [input](08-input.md), [animation](09-animation.md) and [resources](10-resources.md). Investigate [startup, fallback and disposal](06a-lifetime.md), [bound data](08a-binding.md) and [controllers and XR](08b-devices.md). Connect [bones](10a-rigging.md) to [effects](10b-effects.md).
5. Follow [vector drawing](11-vector.md), [paths](12-paths.md), [performance](13-performance.md), [text](14-text.md) and [compositing](15-compositing.md). Compare [graphics backends](13a-backends.md) and [thread scheduling](13b-threading.md). Explain why a curve stays smooth under magnification.
6. Build [the Rust renderer](16-wgpu.md). Read [mesh data](17-mesh.md), [lighting](18-lighting.md), [effects](19-effects.md) and [porting](20-port.md). Draw one scene outside Rive.
7. Change [simulation](21-simulation.md), [controls](22-controls.md), [defense](23-ai.md) and [replays](24-replay.md). Trace [sound and foot contact](24a-sound.md). Check [the tests](25-testing.md). Finish with [measurement](26-measure.md).
8. Investigate a failure. Start with [browser options and cleanup](28-browser-contracts.md), [match state across restarts](29-match-state.md), [the graphics bridge](30-gpu-bridge.md), [renderer behavior](31-renderer-contracts.md) or [live scene copies](32-artboard-instance.md). Use [the source review](27-review.md) to check the evidence.

## How to test a claim

**Key insight.** A film can show possession changing after a tackle. To test whether holding S caused the change, run the same setup twice. Use a fresh match each time. The following test body belongs inside a case with the Match module available as M.

```luau
for _,held in ipairs({false,true}) do
    local g=M.new()
    M.reset(g,-1)
    g.playing=true
    M.key(g,83,held)
    M.advance(g,1.25)
    print(held,g.owner)
    expect(g.owner).is(if held then 4 else 8)
end
```

Player eight starts with the ball. Values one through four indicate user team possession. Zero indicates that nobody holds the ball. The paired test printed 8 with S up and 4 with S held. This experiment concerns the editable simulation. A corresponding claim about the supplied game requires matching evidence from that game.

```mermaid
flowchart TD
 A[Fresh opposing kickoff] --> B[Hold S]
 A --> C[Leave S up]
 B --> D[Read owner after 1.25 seconds]
 C --> E[Read owner after 1.25 seconds]
 D --> F[Compare]
 E --> F
```
