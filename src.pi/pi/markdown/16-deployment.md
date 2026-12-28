# Where Pi runs, from one laptop to a cloud-hosted session

Ask four questions separately. Where is the page rendered? Which machine owns the session database and scheduler? Where does a tool touch the filesystem? Where does the model run? In Roam those answers can name four different machines.

The shipped [runner](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/runner) forks a session worker on the same machine as the Pi server. The server and worker use separate stores. Choosing a remote working machine moves operations such as reading a file or starting a process. Opening the page through Radius changes how the client reaches the Pi. Neither action moves that worker's database.

## A map of the running system

```mermaid
flowchart TD
    B[Browser or native WebView] -->|direct| S
    B -->|remote page| R[Radius relay]
    subgraph PiHost[Pi host]
      S[Roam server and Chord host] --> Index[Server SQLite store]
      S -->|IPC| W[Session worker]
      W --> H[Durable Harness]
      H --> DB[Worker SQLite via StoreStorage]
      H --> Q[QuickJS thread]
      H --> A[pi-ai provider client]
      H --> E[Tool and environment selection]
      E --> L[Local Node or pi-env]
    end
    S -->|outbound host link| R
    R -->|relayed channels| S
    E -->|SSH| SSH[Remote pi-env daemon]
    E -->|through server relay| M[Enrolled Radius machine]
    A --> Model[Local or hosted inference endpoint]
    S -.->|optional upload| Backup[Backup target]
    W -.->|optional upload| Backup
```

The arrows name different kinds of traffic. An IPC call to the session worker, an authenticated browser hold, a remote command, a provider stream and a backup upload have different lifetimes. The desktop window can go away while all the others continue.

## Which packages are actually in Roam?

The direct dependencies below come from `apps/roam/package.json` at `d5c6ac060b`. “Shared dependency” means a package on Roam's dependency path. “Separate” means the package has another role in this repository. The [generated inventory](06-inventory.md) lists package-to-package edges and all built-in plugins.

| Directory under packages | Relationship | Where to observe it |
| --- | --- | --- |
| `chord` | Direct | Server, worker and page hosts, object contracts, links, permissions, stores and plugin reload |
| `durable` | Direct | Worker scheduler, entries, documents, task checkpoints, views and recovery |
| `ai` | Direct | Provider definitions on server and request execution in session worker |
| `schema` | Direct | Contract values, manifests, tool arguments and protocol validation |
| `codemode` | Direct | JavaScript orchestrator in a worker thread, calling injected tools |
| `env` | Direct | Node-side execution clients and a Rust daemon on local or remote machines |
| `mcp` | Direct | MCP plugin discovers and invokes external tools using the selected transport |
| `telemetry` | Shared dependency and explicit development dependency | Chord, Durable and pi-ai instrumentation, optional recorders in Roam tests |
| `agent` | Separate | In-process loop used by the CLI. Durable implements Roam's turn scheduler |
| `coding-agent` | Separate | Terminal app, SDK, RPC and extension host. Roam has its own provider and session integration |
| `tui` | Separate | Terminal rendering for the CLI. Roam draws React UI and uses a separate terminal emulator |
| `evals` | Separate | Evaluates coding-agent behavior. Roam has its own server, worker and browser tests |

The distinction matters when making changes. Editing `packages/agent/src/agent-loop.ts` can change CLI tool scheduling without changing Roam. Editing a shared provider in pi-ai can affect both. A successful coding-agent evaluation provides no evidence that a Roam page can reattach after the worker process exits.

### Follow a package into a running process

- [Chord](12-chord.md) routes a call from a page to a worker. [Durable](07-durable-internals.md) decides what work remains when that worker restarts.
- [Code mode and recovery](03-recovery.md) explains how a script calls tools. [Environments and MCP](14-env-mcp.md) follows the resulting file, program and network operations to their destinations.
- [Models, schema and telemetry](15-models-telemetry.md) follows a provider request from account selection to the evidence visible after a turn.
- [Agent, coding-agent, TUI and evals](13-cli-evals.md) follows a second conversation started by typing `pi` in a Roam terminal.

## Deployment choices and what survives

| Situation | Session and storage | Tools and working files | If connectivity disappears |
| --- | --- | --- | --- |
| Desktop or browser on the same machine | Pi host | Local Node or daemon according to operation | Closing the page releases holds. Existing work may continue |
| Phone reaching a Pi through Radius | Same Pi host | Whatever location that conversation selected | The page loses its live link. Reconnect rechecks sign-in and access |
| Pi running on a persistent Linux host | Linux host running the server and worker | Its local files or another selected machine | A disconnected laptop can return while the Linux host remains available |
| Session targeting SSH | Pi host | Remote daemon and remote working directory | Local history remains available. In-flight external effects may require reconciliation |
| Session targeting a Radius machine | Pi host | Enrolled machine through the Radius connection | Tool availability follows the machine connection. Moving the session changes later work |
| Standalone Cloudflare sample | SQLite-backed Durable Object | Only capabilities wired into the sample | Platform alarms can wake a new instance to resume work |

The Linux row describes a placement supported by the process architecture. It is not a claim that a managed Roam service provisions a Linux host for each user. A continuously available server needs durable local data, the matching runtime and plugin code, connectivity to the required services and access to its credential vault. A backup and an operational server are different resources.

## Follow one question across four machines

Imagine a phone opens a session on a home Mac through Radius. The session works on a Linux box over SSH. Its chosen provider runs in a hosted data center. The question is “Which test failed, and what changed in that file?”

1. The phone renders the web facets and reestablishes a Chord hold. The relay passes the connection to the Mac. The server checks the person and session rights, and the local runner starts the worker if needed.
2. The Mac's worker admits the input in its Durable store. The generation resolves the chosen model. The worker contacts the provider with the context and tools. The Linux machine does not receive the entire transcript merely because it is the working location.
3. A code mode script in the Mac worker can invoke a test command on Linux and read a matching source range. The SSH daemon carries out those operations. The script can extract only the failure and relevant lines for the next model turn. An MCP operation may follow a different route depending on how its server was configured.
4. The provider sees the prompt and the results the application includes. Tool output can contain information from the remote checkout. Keeping the database on the Mac does not imply that all content stays on the Mac.
5. The answer settles the submission on the Mac. The page watches the current window. If the phone disconnected, the worker can finish without it. If the Mac went to sleep, the relay cannot execute the Mac's scheduled work on its behalf. If the Linux box went offline, a failed command and an interrupted model request require different diagnosis.

Opening a subagent in another tab adds a conversation inside the same session worker. A different machine selection for that helper can move its tools elsewhere. It does not give it a separate copy of the project. Two agents operating on the same directory can still interfere.

## The cloud has several independent roles

| Service | What crosses the boundary | What remains on the Pi |
| --- | --- | --- |
| Radius remote access | Page traffic, application links, identity and admission information | Server, worker, policy evaluation and primary stores |
| Radius machine access | Machine operations through a brokered connection | Agent scheduler, conversation history and provider selection |
| Model gateway | Model request, supplied context and streamed response | Tool orchestration and session commits |
| Port forwarding | Requests to a separate running product | Ownership of its process remains with the selected machine |
| Backup target | Store synchronization data | Active writer and scheduler until an explicit restore or move |

A port forward is a way to reach a server already running on a machine. It is not a deployment job. Similarly, a restored database can resume eligible work once the right code and credentials are available. It does not restore a running operating-system process. The backup UI in this revision gates new enablement while existing configurations can continue. Consult the [Chord chapter](12-chord.md) for store synchronization.

The Radius machine relay keeps the owner bearer on the server when opening machine channels. Model authorization is a distinct path. `plugins/radius/radius-models.ts` can return request authentication to a worker using Radius models. Avoid generalizing the machine relay's credential boundary to all model traffic.

## What is packaged

The build and release paths distinguish three roles.

- **Pi server installation.** `apps/roam/docs/install.md` describes a package with Node, Pi Roam and matching pi-env assets. The release workflow is `.github/workflows/pi-roam-release.yml`. A source checkout can run `apps/roam/src/bin.ts` directly after setup. Its default local runner launches workers on that same host.
- **Machine-only installation.** The machine mode enrolls pi-env with Radius. It needs the machine daemon and its local account. It does not install a second copy of the Roam application or create a new Roam workspace. The install document identifies planned and platform-specific pieces, including separate Windows enrollment status.
- **Native application.** macOS and Windows have their own release workflows, WebView hosts and startup behavior. See [the native client comparison](05-hosts.md). An installed website's service worker is another component entirely. It caches the web shell.

For a custom server hostname, Roam's public-address settings and network infrastructure each have work to do. For Radius, the outbound registration and relay carry reachability. See [sharing and forwarding](09-sharing.md) for the two paths. A container or a virtual machine does not eliminate the one-writer requirement. The built-in process runner and local files assume coordinated ownership of each session.

## A real Cloudflare host, in a separate repository

The sibling [pi-durable-cloudflare example](https://github.com/earendil-works/pi-durable-cloudflare/tree/b68bf924c6668c92a2da3413b4261ed8b8276f32) places the **Harness itself** in Cloudflare. The local example was at `dcb56ce`. This comparison uses upstream `b68bf92`, whose [manifest](https://github.com/earendil-works/pi-durable-cloudflare/blob/b68bf924c6668c92a2da3413b4261ed8b8276f32/package.json) pins the relevant Pi libraries at 1.5.2. The Roam monorepo snapshot is 1.12.0. Compare ownership and recovery contracts across these versions, not exact call signatures.

```mermaid
sequenceDiagram
    participant B as Sample browser
    participant W as Cloudflare Worker
    participant O as Session Durable Object
    participant S as Object SQLite
    participant A as Platform alarm
    B->>W: POST /api/sessions
    W-->>B: Session UUID and page URL
    B->>W: Upgrade session WebSocket
    W->>O: Select object by session ID
    O->>S: Open Durable storage
    O->>A: Arm recovery wake
    O->>O: Resume and watch conversations
    O-->>B: Session updates
    A->>O: Wake for due work or recovery
    O->>O: Resume and inspect next wake
```

- [src/index.ts](https://github.com/earendil-works/pi-durable-cloudflare/blob/b68bf924c6668c92a2da3413b4261ed8b8276f32/src/index.ts) creates a UUID and route. On WebSocket upgrade it dispatches through `env.SESSIONS.getByName`. The binding in `wrangler.jsonc` addresses the Session Durable Object.
- [src/session.ts](https://github.com/earendil-works/pi-durable-cloudflare/blob/b68bf924c6668c92a2da3413b4261ed8b8276f32/src/session.ts) opens `openDurableObjectSqliteStorage(this.ctx.storage)`, creates a Harness, resumes, watches the task graph and manages connections. The platform can evict the JavaScript instance. Task and conversation records remain available.
- The host arms recovery **before** admission or resumption. Relying entirely on an after-commit callback would leave a gap if the instance died after storing work but before scheduling its wake. The alarm tracks the earlier of the next sleep and a 60-second heartbeat while active. Alarm handling rechecks the desired wake even when an alarm was early or repeated.
- The [sample README](https://github.com/earendil-works/pi-durable-cloudflare/blob/b68bf924c6668c92a2da3413b4261ed8b8276f32/README.md) explicitly omits authentication and rate limiting. A sample session URL therefore has different semantics from a Roam invitation. Roam's roles, native bridges, machine integrations and plugin system are not supplied by choosing a Durable Object backend.

The reusable element is the Durable programming model. The host supplies identity, ownership of the store, execution capabilities, wake delivery and the protocol used by clients. That is why a browser can appear to resume the same conversation in both systems while the recovery mechanisms underneath are different.
