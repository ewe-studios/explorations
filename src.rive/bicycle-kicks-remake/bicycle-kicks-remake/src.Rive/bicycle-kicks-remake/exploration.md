---
location: /Volumes/MacSSD/GitSources/src.Rive/bicycle-kicks-remake
explored_at: 2026-12-26
---
# Bicycle Kicks from input to pixels

**Play and study the native game.** Follow [the move from Rive to Rust](markdown/41-native-port.md), [the dribble and bicycle kick](markdown/42-native-game.md), [the GPU data layout](markdown/43-native-gpu.md), [window sizing and sound](markdown/44-native-hud.md), [the Metal measurements](markdown/45-native-cost.md) and [the reproducible workload](markdown/46-native-lab.md).

Start with [the reading guide](markdown/README.md) or [open the built book](html/index.html). The supplied export contains a script-controlled layout. Its shaders support drawing both the park and the players. Smaller artboards supply layout and animation. The study follows that design from the saved file to runtime behavior, then builds a separate rendering experiment.

Use [the architecture](markdown/01-architecture.md) for file records. Follow [the native execution path](markdown/02-runtime.md) and [the browser host](markdown/06-web-host.md) to study playback. Use [the experiment](markdown/26-measure.md) to distinguish a matching scene from measured performance. Try [one pass on paper](markdown/00a-one-pass.md), [the interactive calculation](media/pass.html) and [the code and math guide](markdown/00b-reading-code.md). Use [the source review](markdown/27-review.md) to check what each experiment establishes. See [the study record](spec.md) for exact revisions and limitations.

[Search the runtime and inspect the game file](media/atlas/index.html). Follow [a call through native and browser memory](markdown/33-host-calls.md) or [decode one animation and measure copy-on-write](markdown/34-stored-values.md). The reference and its source files are for local study.

## Inside the native runtime

Take the same symptom through six different checks. A player taps a button but the badge above a teammate stays still. Each row identifies one place to look and a result that tells you where to go next.

| Question | Check | Prediction |
|---|---|---|
| Does movement reach the badge? | [Component dependencies](markdown/35-runtime-core.md) | The parent updates before the child reads its world position. |
| Did the press choose an action? | [State machines](markdown/36-runtime-state.md) | Two layers can use one trigger. Changing a comparison can change the winner. |
| Which value wins? | [Data binding](markdown/37-runtime-binding.md) | Reversing the primary direction need not reverse the order of reconciliation. |
| Did the content move under a stationary window? | [Layout and scrolling](markdown/38-runtime-layout.md) | The viewport and the content can have different widths. |
| Was that frame actually requested? | [Command queue](markdown/39-runtime-queue.md) | A newer draw request with the same key can replace a pending one. |
| Did movement produce ink? | [Run the native experiment](markdown/40-native-lab.md) | At frame 36 the letter moves to about 775 while the path count stays zero. |

For the entire route start at [file import](markdown/02-runtime.md), follow [one live instance](markdown/32-artboard-instance.md) and finish with [paths on the GPU](markdown/11-vector.md). The badge scenario is a debugging exercise. Check [the scene evidence](markdown/04-scenes.md) before attributing any particular implementation to the supplied game.

