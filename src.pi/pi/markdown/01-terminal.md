# A terminal prompt from input to history

For a side-by-side comparison with Roam, see [the agent loop and evaluation walkthrough](13-cli-evals.md) and [execution environments](14-env-mcp.md).

Start at `packages/coding-agent/src/cli.ts` and `main.ts`. The CLI resolves arguments, working directory, resources and session selection. The SDK exposes session construction through `core/sdk.ts`. Both paths reach `AgentSession`, which connects application behavior to `packages/agent/src/agent.ts`. An embedding that only needs a loop can work directly with agent-core and supply its own persistence.

## Choose the interface

| Consumer | Path under coding-agent/src | Output contract |
| --- | --- | --- |
| Interactive terminal | `modes/interactive/` | Editor input, streaming components, commands and overlays |
| Script | `modes/print-mode.ts` | Final text or JSON event lines with `modes/json-event.ts` |
| Controlling process | `modes/rpc/` | JSONL commands on stdin, correlated responses and events on stdout |
| TypeScript app | `index.ts` and `core/sdk.ts` | In-process session, methods and event subscription |

For a terminal repaint bug follow `packages/tui/src/stdin-buffer.ts`, `keys.ts`, `tui.ts` and the main or alternate screen renderer. Components return cached, read-only lines from `render(width)`. A component must fit the display width and invalidate stale caches. Differential output means that mutating an array returned by a component can also damage the baseline used to decide what changed.

## Follow a two-tool turn

Consider “Read the configuration and the test fixture, then explain the difference.”

1. The application expands prompt templates and assembles instructions, skill descriptions and the active branch. Skill bodies can load on demand. Extensions can transform context. In `packages/agent/src/agent-loop.ts`, `transformContext` runs before `convertToLlm` so application-only messages can be filtered or converted.
2. A provider streams content and tool arguments. The application can render partial content. Tool execution needs the finalized call and validated arguments. Look at `packages/schema` for the JSON Schema implementation shared by the loop and model layer.
3. Agent-core's default parallel mode preflights calls in order, then runs the allowed calls concurrently. If the second read finishes first, its completion event can arrive first. The tool-result messages supplied to the next turn still follow the assistant's call order. One sequential-only tool forces a sequential batch.
4. The loop consumes steering at a turn boundary. Follow-ups wait until outstanding work finishes. The next request includes the two results. With a final answer and no more queued work, the run ends.

The standard `createCodingTools` factory builds read, bash, edit and write. `createReadOnlyTools` selects read, grep, find and ls. Inspect `core/tools/index.ts` and the resolved session options before assuming which tools a particular run exposed. The optional code mode tool lets a script reduce the two reads to a small result before sending it back to the model.

## Resolve the model and credentials

`packages/ai/src/models.ts` exposes collections. Use `builtinModels()` for built-ins or `createModels()` with explicit providers. A model lookup takes provider and model ID. `stream` yields incremental events and `complete` returns the completed response. Image generation and classification have separate registries. The generated catalog is a baseline. A running application can supply newer catalog data and custom endpoints.

In the CLI, trace `core/model-resolver.ts`, `model-registry.ts`, `provider-composer.ts` and `auth-storage.ts`. A model can be present in the catalog without usable credentials. Inspect the effective provider, endpoint, applicable environment key and saved login separately. `/login` configures supported subscriptions or keys. Keep provider secrets out of session exports and debugging output.

When switching providers, preserve the message and tool-result relationships. Provider-specific reasoning metadata and continuation handles may only work on the original service. Reconstruct the request from history if continuation is unavailable. For billing, `usage.cost.totalFromProvider` distinguishes provider-reported totals from catalog estimates. See [the provider API](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/packages/ai/README.md).

## Reconstruct memory

`core/session-manager.ts` records JSONL under `~/.pi/agent/sessions/` by default. A header identifies the session. Entries have `id` and `parentId`. If A leads to B and then C, returning to B and writing D retains C in the file while the active path becomes A, B, D. Reading every line into a flat prompt would introduce a response from the abandoned branch.

Compaction records a summary and a retained history boundary. Later requests use the summary and retained messages while the original entries remain available for navigation. Forking into a separate file differs from changing the current leaf. Inspect `core/compaction/` and `docs/session-format.md` when diagnosing missing context. A persisted tool call by itself gives the CLI no durable task checkpoint.

## Extend a trusted project

`PI_CODING_AGENT_DIR` changes the default `~/.pi/agent`. User settings, auth, models, keybindings and MCP connections live there. Project `.pi` configuration loads after trust, except for the early `sessionDir` lookup. `core/resource-loader.ts` discovers resources. A template expands input, a skill supplies instructions, a theme changes presentation, and an extension executes TypeScript inside the process. The extension runner dispatches lifecycle events, tool hooks and commands. Use `/reload` after changing resources.

MCP is now a first-party client. `pi mcp list` inspects configured servers. `packages/mcp` supports stdio, Streamable HTTP, an externally started process pipe and an in-memory test transport. Distinguish an MCP connectivity error from a tool registration error by checking server discovery before inspecting the model's tool list. Roam integrates the client through a separate plugin.
