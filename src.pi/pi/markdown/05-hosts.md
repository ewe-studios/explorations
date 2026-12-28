# Chord, Roam plugins and native clients

## A server, a worker and a page

`apps/roam/src/bin.ts` selects a Pi. The default listens on `127.0.0.1:8799`. A named Pi normally records its first free port in `port.json`. `start` runs under `supervisor.ts`, while `server` stays in the foreground. Unix sockets or Windows named pipes carry local control commands. The page reaches the server through HTTP and a WebSocket at `/chord`. The server relays holds and calls across IPC to workers.

Chord's contract supplies an object name, parameters, host, version, readable state and methods. A facet serves an implementation on one host. A reference keeps an instance live. A person can have several devices and one caller identity. The sign-in plugin issues one-time owner links and keeps a hash of the sign-in token. Radius can connect a Pi to an account. Authority still depends on the operation, target and workspace.

`src/things/store.ts` owns the things tables. A thing is an instance of a kind, such as a document or an agent. The server derives effective rights called **ticks** from roles, placement, workspace and the kind's rules. For example, a session caller may read a transcript yet lack permission to send. Server route admission and worker method admission both matter. Opening a document as an agent checks the agent's own rights. A person's ability to see its title does not give a tool permission to edit it.

## What does attaching a document mean?

| User action | Durable record or backing data | What reaches the agent |
| --- | --- | --- |
| Drop a local file into the composer | Uploaded file on the selected machine, then a message mentioning its path | A file mention, usable through the relevant tools |
| Mention a shared Markdown document | Server-owned text snapshot and log, separate from the conversation | Expansion during submit and permitted document tools |
| Track a workflow's progress | Named JSON document in a Durable transaction | Application state, visible to a model only through an integration that exposes it |
| Include an image in a conversation | Entry content or queued input in the worker | Model content according to provider support, image references in Roam's view |

**Upload.** `plugins/transcript/uploads.ts` tracks chips in the page. Pressing Send while an upload is pending clears the field but leaves the send in the page until the upload succeeds. Failure returns the draft. Closing the page during upload can lose this pending work. `plugins/files` places the file under `<uploads>/<session>/` with a short random prefix on the conversation's machine. Successful transfer and durable input admission are separate events.

**Shared document.** `plugins/markdown-documents/server.ts` declares a `DocumentText` per thing. The page's `live-text.ts` uses `useCollabText`. The worker's `worker.ts` contributes read, make, write and edit tools and expands mentions. People send comments as input. The model does not receive a turn for every keystroke.

1. `src/things/text-session.ts` opens a snapshot and follows the owner's log. Local edits appear immediately, normally batching once per animation frame with one batch outstanding. A failed call retries when a new log value signals connectivity.
2. `text-source.ts` persists log and snapshot per thing. Owner changes run inside the source transaction. `text-log.ts` and `text-client.ts` handle the edits and client state. Deleted identifiers remain available so a delayed insertion can still name its position.
3. `text-fold.ts` measures the ID runs periodically. Too many deleted runs or IDs exceeding roughly one quarter of text size plus 16 KiB can trigger a fold. The owner assigns fresh IDs and checkpoints the text. Clients at the fold map pending edits by position. A client behind the retained log resynchronizes from a snapshot and maps edits over the text difference.

**JSON state.** Chord Delta addresses a different problem. Given ordered revisions, it transfers exact changes. In `packages/chord/src/delta/`, a tracker prepares a change from a draft. Adoption installs the revision. `applyImmutable` reconstructs it with structural sharing. A consumer that mutates a retained revision can corrupt later results. `diffRevisions` compares existing values when a tracked draft was unavailable.

```json
[
  ["a", ["answer"], "world"],
  ["s", ["status"], "done"],
  ["p", ["pending"], 0, 1, []]
]
```

Applied to `{"answer":"hello ","status":"running","pending":[7]}` this appends text, sets the status and removes the first pending item. For growing text `appendText` records the chunk directly, avoiding repeated prefix comparisons. A large diff may become a replacement. These ordered operations require a matching base. They do not resolve two independent authors editing the same text. The collaborative text layer above handles that case.

## Where the code executes

```mermaid
flowchart LR
    Page[Page on viewing device] --> Server[Pi server]
    Server --> Worker[Session worker process]
    Worker --> VM[QuickJS in worker thread]
    VM -->|Injected call| Host[Host tool handler]
    Host --> Doc[Server document object]
    Host --> Local[Local Node or pi-env daemon]
    Host --> Machine[Enrolled Radius machine]
    Host --> Remote[Remote pi-env daemon over SSH]
    Worker --> Provider[Model service]
```

The model supplies JavaScript. Roam's `src/codemode-worker.ts` loads the separate worker entry from `pi-codemode`. `packages/codemode/src/runtime/worker.ts` runs one script in a fresh QuickJS WebAssembly instance. The worker thread can be terminated on timeout without a spinning script blocking the session's event loop. The VM has no ambient Node filesystem or network API. It delegates through functions the host provided. Those functions determine what the script can do.

A script can discover a namespace with `api(...)`, select tools, branch on structured results, run independent lookups concurrently and return only a small summary. A script that needs Python, a compiler or git can call an offered shell tool. That command runs on the selected machine. JavaScript orchestration stays in the session worker's thread. The model service, the device showing the page and the machine compiling the code can all be different.

`packages/env/src/` implements the client and `packages/env/daemon/` the Rust program speaking a framed protocol over stdin and stdout. On This device, non-Windows hosts can use Node alone or delegate listing, search, programs and kept terminals to a daemon. Node alone lacks kept terminals. Windows uses the daemon for commands too. With `PI_ROAM_LOCAL_PI_ENV=1` the daemon handles files as well. See [the local mode table](14-env-mcp.md). With SSH, the Durable store and model credentials stay on the Pi while file operations run remotely. Loss of a connection alone cannot prove a remote side effect did not happen. Consult the [recovery table](03-recovery.md) before repeating an operation.

## Plugin lifecycle

Start with `plugins/markdown-documents/` as an example. `plugin.json` declares identity and requirements, `contract.ts` defines shared shapes, `server.ts` owns service behavior, `worker.ts` contributes agent capabilities and `web.tsx` provides the page. `src/api/v1/` exposes the imports available to plugin authors. Server and worker plugins execute trusted code outside the model's QuickJS sandbox.

`src/required-plugins.ts` names six base requirements. Sign-in authenticates links, chrome fills the page, things supplies shared components, host-bridge connects native windows, control serves owner operations and runner manages processes. Policy and dependencies can require more. If discovery cannot satisfy a required plugin, startup fails or an apply leaves the existing set in place.

`pi-roam plugin check` validates a repository. `pi-roam apply` rebuilds changed plugins and rolls them out across hosts. `pi-roam restart` picks up base changes. A changed stored definition needs an explicit version and migration. Chord checks fingerprints, so editing a table definition in place can prevent the owning object from opening. See `apps/roam/docs/data.md` for migration tests.

## Native windows

| Host | Implementation | Connection and lifecycle |
| --- | --- | --- |
| `apps/roam-mac` | SwiftUI WebView, Apple Silicon, macOS 26.2+, App and PiKit | Packaged app can start local Pis and switch windows among local and Radius Pis. Debug builds expect a running Pi |
| `apps/roam-windows` | C#, WinUI 3, WebView2, Windows 11 x64 or ARM64 | Pi.Core verifies the named pipe holder and requests origin and owner links. It expects the CLI to manage the server. There is a stand-in before default setup |
| Browser | React page, Navigation API | Connects directly to the Pi page without native window integration |

The host bridge communicates covered areas, theme, route and first paint so the window can uncover a usable page. A signed-out page has a small server-supplied bridge even before the signed-in plugins can load. For a blank desktop window, isolate server availability, sign-in and page readiness before debugging the model loop.
