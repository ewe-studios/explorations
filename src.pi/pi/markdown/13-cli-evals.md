# Which Pi runs when you open a terminal in Roam?

Suppose you ask Roam to start a development server, open its terminal, then run `pi` at a shell prompt there. You can now have **two independent conversations**. The first belongs to Roam's session worker. The second belongs to a CLI process on the machine hosting the shell, if that machine has Pi installed. They might edit the same files. Each builds its own model context, chooses credentials and records history independently. Closing the shell can end the CLI while the Roam conversation remains accessible.

## Follow the imports

The workspace manifests and source imports at `d5c6ac060b29` give the following boundaries. Package names below omit the `@earendil-works/` scope.

| Directory | What calls it | What survives in Roam |
| --- | --- | --- |
| `packages/agent` | `pi-coding-agent` embeds `pi-agent-core`, which uses `pi-ai` and `pi-schema`. | Roam shares the model and schema layers. Its harness and Durable workers own turn processing. |
| `packages/coding-agent` | The `pi` executable, SDK consumers and the evaluation harness construct an `AgentSession`. | Roam has its own session, provider and tool wiring. Both stacks consume Code Mode and MCP packages. |
| `packages/tui` | Interactive CLI mode renders components to a terminal. | Roam's web terminal emulates a terminal capable of displaying any program's output. It carries over some palette and matching logic. |
| `packages/evals` | A private Vitest workspace drives the coding-agent SDK. | Useful experimental evidence for shared tool interfaces. No runtime dependency or Roam deployment gate follows from the manifest. |

None of these four packages is on Roam's application runtime import path in this checkout. The distinction applies whether the Pi server is running locally or reached through a hosted route. Some deliberate similarities explain why the boundaries are easy to miss.

- `apps/roam/plugins/terminals/color-space.ts` carries over color math from `packages/tui/src/oklab.ts` and `colors.ts`. Compare `terminal-palette.ts` and `color-levels.ts` with the coding agent's `modes/interactive/theme/system-theme.ts`. The plugin's `test/color-space.test.ts` checks the expected conversions.
- `apps/roam/plugins/providers/model-list.ts` adapts fuzzy matching from `packages/tui/src/fuzzy.ts`. The provider API in `apps/roam/src/api/v1/shared/providers.ts` mirrors CLI client identity conventions. A familiar provider name or request header tells you little about where session state lives.
- `apps/roam/plugins/model-tools/model-calls.ts` follows the CLI's Code Mode calling conventions. The active host still determines which operations are registered and where they execute. See [the runtime](11-runtime.md).

## Inspect a CLI turn at three different times

[The terminal walkthrough](01-terminal.md) explains command selection, tool scheduling and session trees. For debugging, distinguish what a listener has seen, what the session has saved and whether the run has finished.

**At construction.** In `packages/coding-agent/src/main.ts`, follow the runtime factory into `core/agent-session-runtime.ts` and `core/agent-session-services.ts`. The working directory matters because settings, loaded resources and trust affect the services used for a session. The runtime can replace the session and report diagnostics. In `core/sdk.ts`, `createAgentSession` restores the selected history branch, constructs an `Agent` with the model runtime's streaming function and hooks, then wraps it with `AgentSession`. The initially empty tools and prompt on the bare agent are an intermediate construction state. Look at session setup to determine the effective tools.

**While a tool is running.** In `packages/agent/src/agent.ts`, `processEvents` updates state before awaiting listeners in sequence. An assistant message can be visible in `streamingMessage` while it is still changing. On `message_end`, the final message joins the agent's messages. Execution start and end maintain pending tool call IDs. In `packages/coding-agent/src/core/agent-session.ts` the session dispatches events to extensions and listeners and handles the corresponding history writes. A listener can see a completed message before the session appends its entry. Custom entries have their own persistence path. A UI event alone cannot certify a disk write.

**At completion.** A second direct prompt during an active run can fail. Steering and follow-up queues express different intentions about when to inject another user message. Preparation may trigger compaction, and `agent_end` can carry a retry indication at the session layer. Even for a successful final turn, the underlying `runWithLifecycle` must let listeners return and finish cleanup before its active-run promise resolves. Await `waitForIdle()` from outside that listener chain. Waiting inside a listener for the run that awaits the same listener can stall both.

That promise, the abort controller and the pending tool ID set live in the process. Restarting the CLI can restore a saved conversation branch. It cannot reconstitute a JavaScript promise from the IDs. [Durable internals](07-durable-internals.md) explain the separate persisted state Roam uses to resume work. Likewise, the optional `packages/agent/src/proxy.ts` transports inference updates and rebuilds partial messages. It does not provide Roam's session discovery, sharing or reconnection protocol.

For regression examples, start with `packages/agent/test/agent.test.ts` and `agent-loop.test.ts`. Then compare `packages/coding-agent/test/agent-session-auto-compaction-queue.test.ts`, `agent-session-retry.test.ts` and `agent-session-tree-navigation.test.ts`. Those cases exercise different boundaries between queued input, completed turns and restored history.

## Rendering a terminal and keeping a shell alive

The CLI's `modes/interactive/tui-renderer.ts` selects and wraps `TuiMainScreen` or `TuiAltScreen`. In `packages/tui/src/tui.ts` the component tree handles focus, overlays and scheduled renders. `tui-main-screen.ts` bounds large writes during full renders, preserving surrogate pairs across chunks. The alternate screen controls its own viewport, scrolling and search. The result is a stream of terminal instructions. The CLI has no need to know whether the receiving terminal is a desktop application or a browser connected to a remote machine.

Follow a Roam terminal in the opposite direction. The paths in this sequence are under `apps/roam/plugins/terminals` unless otherwise indicated.

1. **Open a shell.** `host.ts` manages the server's terminal records. The chosen machine runs the process attached to a pseudo-terminal through the environment daemon. Look in `packages/env/daemon/src/kept/` at `holder.rs` and `attachment.rs` for the separation between keeping a program alive and attaching a reader. Local, SSH and Radius machine connections change where the shell runs. Choosing a remote machine does not move the Roam conversation worker there.
2. **Attach a viewer.** `Terminals.attach` supplies a signed, single-use URL under `/x/pi.terminals/attach/<session>/<terminal>`. `attach.ts` and `attach-socket.ts` handle a separate WebSocket for terminal traffic. The session and terminal IDs identify the target. Access also matters. Machine Read permits viewing, while Use permits input and driving size. In session terms an Editor can type while a Viewer or Participant can watch. The server discards input from a read-only viewer. Access changes can force reattachment or closure. This short-lived socket URL is distinct from a [shareable app link](09-sharing.md).
3. **Paint a screen.** The server uses a headless libghostty-vt WebAssembly instance to interpret terminal output. A viewer receives a snapshot followed by output. On the page, `terminal-session.ts` and `ghostty.ts` maintain local emulator state, and `screen.ts` renders rows in the DOM. `output-pump.ts` spreads parsing across frames and acknowledges consumed output. In `viewer.ts`, an outstanding byte window limits how far a slow viewer falls behind before the server pauses incremental delivery and later resynchronizes with a snapshot.
4. **Let an agent inspect it.** The `pi__terminals__tools` namespace exposes enabled operations through Code Mode. An agent can open a named window in a chosen directory, send input and wait for output. A person can watch that same window. `output-ring.ts` keeps bounded output for cursor-based reads. Session subagents can advance the shared cursor, and a reader can learn that bytes have already fallen out of the buffer. Capturing the current screen answers a different question from asking what printed since the last read. `tools-object.ts` checks Work access per call. For open and send, `TerminalHost.once` uses the Durable task ID to deduplicate retries across a lost worker connection. This is a scoped guard against duplicate side effects. It gives no universal guarantee that arbitrary shell commands run exactly once.

| Failure or action | What the next attachment can recover |
| --- | --- |
| Browser disconnects | The kept program can continue. A new viewer receives current terminal state. |
| Server loses the machine connection | An existing host can resume output from its last absolute byte offset while the daemon retains the program and output. |
| Server restarts | A new host can reconstruct the emulator by requesting retained bytes from offset zero. A finite retained window can limit reconstruction. |
| Explicit terminal close, session archive or removal | The host requests termination and removes the terminal record. Archive cleanup is best effort if the machine cannot be reached. Restoring conversation history does not resurrect that shell. |

Compare `packages/tui/test/tui-render.test.ts` and `tui-alt-screen.test.ts` with the Roam plugin's `test/kept-terminals.test.ts`, `attach.test.ts`, `viewer.test.ts` and `tools-object.test.ts`. A correct CLI redraw cannot establish that reconnect, authorization or duplicate-send handling works. For the surrounding access rules see [access control](10-access.md).

## What the evaluations actually measure

`packages/evals/src/harness.ts` constructs coding-agent services and a workspace-specific session manager, drives prompts and reloads, then records transcript, diagnostics, usage and native session evidence. This is an SDK consumer. It can exercise real provider calls without launching an interactive terminal. The three projects in `vitest.evals.config.ts` answer different questions.

| Project | Example and interpretation |
| --- | --- |
| `host` | `evals/smoke.eval.ts` checks a simple answer and usage without tools. `codemode-tools.eval.ts` asks the model to find the right operations among distractors, address accounts by slug, page through invoices and interpret integer cents. Compare discovery via `api()`, via `tool_search` and via Code Mode with contract details moved into parameter descriptions. |
| `audit` | `evals/documentation-audit.eval.ts` explicitly scans documentation pages. This is a separate run because it traverses the corpus. |
| `docs` | `evals/tui.docs.eval.ts` uses a recording terminal with a fixed 100 by 30 geometry. Among its cases, a progress bar must handle fractional values and clamp 120% to 100%. It checks generated component behavior under controlled conditions. |

For a documentation comparison, `src/cli.ts` and `src/docker.ts` build paired images from the same workspace packages. The `without_docs` arm removes the coding agent's README, changelog, documentation, examples and related prompt guidance. Both arms strip internal dependency documentation consistently. The measured effect therefore includes the change in prompt guidance. Case discovery must agree before `src/plan.ts` expands the cases, models and repetitions into paired runs with alternating order.

Each arm runs with fresh state as an unprivileged user. Documentation cases restrict the agent's tools to file operations and search. The model provider still needs connectivity and credentials. `src/report.ts` treats a score of at least one as passing and compares paired pass rates in percentage points. A low score is an observed failure. Missing evidence can block a pair and withhold a headline result. One repetition provides little evidence about variation across runs.

From the Pi repository root, `npm test -w packages/evals` checks the runner itself. Inspect `test/harness.test.ts`, `plan.test.ts` and `report.test.ts` before interpreting a report. For live evaluations, configure `PI_PROVIDER`, `PI_MODEL` and provider credentials. `npm run eval -w packages/evals` runs host then Docker documentation comparisons. `npm run eval:audit -w packages/evals` runs the separate audit. Live runs may incur provider charges. Treat the `.eval/` run directories as potentially sensitive because they contain task reports and session transcripts alongside the protocol, expected runs, observations and summary.

To investigate a Roam regression, choose evidence at the relevant boundary. A wrong invoice total may justify rerunning the tool-discovery comparison. A missing turn after reconnect calls for `apps/roam/plugins/harness/test/runtime.test.ts` and `apps/roam/plugins/transcript/test/conversation-paging.test.ts`. For browser behavior, `apps/roam/docs/testing.md` explains when to use a scripted harness, a component page or a full page. The distinction holds for local and hosted sessions alike.
