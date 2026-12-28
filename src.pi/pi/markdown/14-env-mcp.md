# Where Roam runs commands and MCP tools

Imagine opening Roam on a phone, connecting through Radius to Pi on a laptop and asking an agent in a Linux VM's checkout to search internal documentation. The phone renders Roam. The laptop runs Pi and the session worker. The VM owns the checkout. The documentation service executes the search. **Which machine must have the VPN?** For a server added through Roam Settings, the laptop. For an HTTP server loaded from the VM's project configuration, the VM. Even `localhost` changes meaning between those cases.

This chapter follows the implementation at `d5c6ac060b`. Paths beginning with `plugins/` are under `apps/roam/`. Both `@earendil-works/pi-env` and `@earendil-works/pi-mcp` appear in `apps/roam/package.json`. They answer different questions.

- **Durable** records the session's progress and tool outcomes. See [the session walkthrough](07-durable-internals.md) for what can be recovered after a crash.
- **Chords and Roam plugins** decide which machines and servers the caller can see and use. The grants can change during a session.
- **Code mode** lets the agent compose calls in JavaScript. Its evaluator gets a tool interface. The host implementation behind each call chooses where the effect occurs.
- **pi-env** implements execution environments and transports file, program, terminal and network operations to machines.
- **pi-mcp** implements the Model Context Protocol client. A connected server advertises tools, accepts calls and returns content. That server can itself call another service.

## Follow the location before following the process

`plugins/harness/runtime.ts` resolves the calling conversation's working location. `plugins/environments/worker.ts` provides `MachineEnvs`, `MachineProcesses`, `MachineFetches` and `MachineUploads`. A location combines a machine with a working directory. Several directories can share a connection to one machine. A session can simultaneously have conversations working in different locations.

The worker checks the machine reference and the agent's Work grant before starting a program or routing a fetch. Losing the target does not redirect the call to the Pi host. In `plugins/environments/access.ts`, a person's Viewer role supplies See and Editor supplies Use. The session agent's Viewer grant on the machine can supply Work. A person's ability to browse a machine and the agent's ability to execute there are separate decisions. [Access and policy](10-access.md) follows how these grants reach the worker.

### This device means the machine hosting Pi

The server and worker facets both use [local-mode.ts](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/environments/local-mode.ts). The server can own long-lived terminals while a session worker owns a separate daemon connection. Even two operations in the same directory can have different implementations.

| Selected mode | Ordinary files | Short command via exec | Listing, search and programs such as a file's stdio MCP server | Kept terminals |
| --- | --- | --- | --- | --- |
| `node` on non-Windows without daemon | Node | Node | Node walks and `NodeProcesses` | Unavailable |
| `listing` on non-Windows with daemon | Node | Node | pi-env | pi-env |
| `commands` on Windows | Node | pi-env | pi-env | pi-env |
| `pi-env` with `PI_ROAM_LOCAL_PI_ENV=1` | pi-env | pi-env | pi-env | pi-env |

Local HTTP uses local fetch. The forced mode exercises `RemoteExecutionEnv` against a local daemon while keeping the local file identity. Windows uses a job object to end a command's descendants even when their parent has exited. Windows and the forced mode refuse startup if the daemon is missing. `apps/roam/src/daemons.ts` resolves binaries. `PI_ROAM_PI_ENV_DAEMONS` can point to a directory laid out like `packages/env/bin`. The source build is `npm run build:daemon` in `packages/env`.

### Two ways to reach another machine

**SSH.** In `plugins/ssh/worker.ts` the worker obtains an admitted target through `SshTargets`. `host-connections.ts` shares a connection within the worker for a given machine and replaces it on target changes. `packages/env/src/ssh.ts` offers eager `connectSsh` and lazy `sshConnection`. The path checks host identity against trusted keys, determines the target platform and deploys a matching daemon with content and SHA checks. The remote command `pi-env serve` speaks the daemon protocol over standard input and output. A shell command runs with the remote account's OS permissions.

**Radius machine.** In `plugins/radius/machine-connections.ts` and `machine-channels.ts` the worker uses a local ticket and socket to reach the Pi server. The server holds the Radius bearer credential and relays a channel to the enrolled machine. The remote `pi-env agent` runs as a user service with an outbound connection. `relay.ts` and `relayed.ts` carry the same daemon protocol. The relay tracks authorization and closes channels on loss of Work or a change of account. `device-agent.ts` manages the enrollment for the computer user, which can serve more than one Pi.

A browser reaching Pi through `plugins/radius/remote-link.ts` travels in the other direction. An operator can run Pi on a cloud VM, open it remotely, and point a conversation back at an enrolled development machine. In that setup **This device is the VM**. Running Pi locally and opening the same UI remotely leaves its worker local. These deployment choices are independent of a model provider's hosting, Durable's available storage adapters and the location of an MCP service.

Opening an HTTP connection **from** the machine is also separate from publishing a preview **on** that machine. Radius machine forwards are maintained by the agent in `forwards.json` and can outlive Pi. This-device forwards belong to the individual Pi. Plain SSH supplies no equivalent Roam share carrier here. See [URL registration and sharing](09-sharing.md).

## What crosses a pi-env connection

`packages/env/docs/protocol.md` and `packages/env/src/connection.ts` define protocol 1. A `PI-ENV <token>` marker separates startup chatter from the binary stream. The initial `hello` reports platform, architecture, home, working directory and features. The client can check whether the peer supports an optional operation before using it.

Frames use big-endian lengths with a 16 MiB frame limit, a type, request ID, JSON length, metadata and optional raw bytes. This lets simultaneous calls share one channel and carry file or process bytes directly. A request can yield progress before a terminal result or error. Cancellation addresses a particular request. The Rust daemon uses a file operation pool and separate execution paths for running commands, processes, PTYs and watches. Follow `packages/env/daemon/src/main.rs`, `frame.rs`, `fs.rs`, `exec.rs` and `process.rs`.

Three lifetimes matter when a client disappears.

1. **Command.** An abort can signal cancellation to the daemon. Losing the channel leaves uncertainty about how much of a command ran.
2. **Program.** `packages/env/src/process.ts` provides a bidirectional process pipe. An MCP client can exchange many requests over that one program. A handle from a lost connection cannot be reused on its replacement.
3. **Kept terminal.** `terminal.ts` supports detaching from a running PTY. The terminal owner can keep it alive across UI disconnects. Cancelling a command and detaching a viewer have different effects.

The connection sends pings every five seconds and detects inactivity at 30 seconds. An outstanding operation can fail with `{ code: "unknown", lost: true }`. A later request can establish a fresh connection. If the command created a release or an MCP call submitted an order, first consult the destination's state or an idempotency key. A durable record of the attempt cannot establish what a disconnected external process committed.

For HTTP, `packages/env/src/http.ts` supplies `connectionFetch`. It lazily starts `pi-env http` over the existing process channel and uses `httpCredit` to limit response data in flight. DNS and TLS run at the destination machine. This adapter does not automatically reissue a lost HTTP request.

## How a tool gets from configuration to the model

`packages/mcp/src/client.ts` handles negotiation, paginated `tools/list`, `tools/call`, changes to the tool list, progress, ping and cancellation. `protocol/jsonrpc.ts` associates messages with requests. `transports/stdio.ts` launches a program, `pipe.ts` accepts a pipe supplied by the caller, and `streamable-http.ts` supports streamed HTTP responses including SSE and event resumption with `Last-Event-ID`. Resuming an event stream is distinct from resubmitting a tool call. `in-memory.ts` supplies a transport for local peers and testing.

In this checkout the default client starts with `initialize` and `notifications/initialized`, negotiating `2025-11-25` or an accepted older version. On a qualifying rejection such as HTTP 400 it can try `server/discover`. `protocol/stateless.ts` implements the `2026-07-28` path with request metadata on each call. Explicit stateless selection skips the initial stateful negotiation. These are branches in this client version, so a trace need not contain both handshakes.

### Roam has two owners for MCP connections

| Source | Owner and scope | Where a command starts or HTTP leaves |
| --- | --- | --- |
| Settings or agent-created `pi.mcp.server` | Pi server, shared while held and applicable by place | Pi host |
| `~/.config/pi/server/<name>/mcp.json` or Linux `/etc/pi/mcp.json` | Pi server maintains Global server things. Administrator entries win by name | Pi host |
| `~/.config/pi/mcp.json` | Worker reads the working machine's file, enabled by default | Conversation machine |
| `.pi/mcp.json` in the working directory | Worker reads project file when enabled, off by default | Conversation machine |

For the first two rows, `plugins/mcp/connection.ts` and `mcp-session.ts` run HTTP or local `StdioTransport`. The server maintains the available tools and reconnects after a lost connection, with delay increasing from one second to a minute. A policy change can stop a connection. `store.ts` checks device policy at commit when a server's destination changes. A human needs Editor to configure a server, an agent needs Admin, and launching a program also requires the appropriate machine permission. Agent Use on a server lets it call that server's tools.

For the last two rows, `plugins/mcp/file-servers.ts` follows locations and the nearest `pi.mcp.files` switches. Enabling a project file can immediately start a program from that project. The project can switch a machine entry on or off but cannot redefine it. The parser rejects inline credentials, headers, placement directives and general variable interpolation. A same-name environment variable can be inherited. Changing an entry restarts its server. Leaving a location, losing Work or disabling the relevant switch withdraws access, including pending calls.

An HTTP server's key combines namespace and URL. Loopback also includes machine identity. A matching applicable Settings server takes precedence over a file entry. Alias collisions can produce short hash suffixes. `file-tools.ts` combines the advertised namespaces while resolving each actual call against the calling conversation's location. A branch in another checkout cannot borrow an available file server from its sibling merely by using the same name.

### Worked call from a VM

Suppose the VM's enabled project file supplies a `docs` HTTP entry, no Settings server supersedes it and the service advertises `search`. The agent can inspect `api("mcp__docs")` and use the following in code mode.

```ts
const result = await tools.mcp__docs__search({ query: "retention" });
if (result.isError) return result.output;
return result.structuredOutput;
```

1. `plugins/mcp/worker.ts` and `code-mode-tools.ts` expose a normalized input schema and a result schema. A connecting namespace can wait up to a minute for the tool. A failed first connection can end that wait sooner.
2. The call resolves the location and current tool. For a Settings server Pi rechecks Use and the current advertised list. For this file entry `file-server.ts` uses `MachineFetches` to send Streamable HTTP through the VM. A stdio entry would use `MachineProcesses` and `PipeTransport` instead.
3. The internal service receives `tools/call`. If OAuth is required, the effective file configuration holds the sign-in by server key. Requests, including token exchanges, leave via the VM. The VM handles TLS and the access token. Pi retains the stored refresh token. Treat the execution machine as trusted for the requests and credentials it handles.
4. The adapter converts the response to model-facing `output`, `isError` and `structuredOutput`. The latter carries the MCP result without `_meta`. A reported tool error can resolve normally with `isError: true`. Transport failure can reject the call. The worker returns the outcome to the surrounding agent execution.

For a Settings server in `signIn`, `ask_sign_in` creates a human request. An Editor can sign in using the conversation card or Inbox. A resolved request can mean acknowledgment alone. Check `pi__mcp__server__config` for `connected` before continuing. A user's Roam login, the agent's Use grant and the external service's OAuth grant each answer a separate authorization question.

## What the terminal CLI shares

`packages/coding-agent/src/extensions/mcp/` uses the same MCP package through its own built-in extension. Trace `runtime.ts`, `config.ts`, `tools.ts`, `resources.ts` and `oauth.ts` alongside `packages/coding-agent/docs/mcp.md`. The CLI has no direct pi-env dependency. Its configuration is `~/.pi/agent/mcp.json` and a trusted project's `.pi/mcp.json`. A project definition can replace a same-name entry, with special handling for enabled or exposure overrides. Roam's machine-file rules differ.

The CLI defaults to code mode and also supports deferred discovery through `tool_search`, direct model exposure and hidden tools. It offers resource handling and extension hooks, including parent call identity for nested calls. Inspect with `pi mcp list` or `/mcp`, reload with `/reload` and disable with `--no-mcp`. An SDK host must arrange loading of the built-in extensions it wants. Finding an MCP server in a terminal session alone tells you little about its visibility to a Roam conversation.

## Checks to repeat when upgrading

These are source and test references for the reviewed revision. No live SSH, Radius or OAuth deployment was exercised for this chapter.

- `packages/env/test/` covers protocol loss in `connection.test.ts`, local and remote parity in `conformance.test.ts` and `differential.test.ts`, and lifetimes in `remote-abort.test.ts`, `http.test.ts`, `kept-terminal.test.ts`, `agent.test.ts` and `ssh.test.ts`.
- `packages/mcp/test/` covers negotiation and transports in `client.test.ts`, `pipe.test.ts` and `streamable-http.test.ts` and sign-in in `oauth.test.ts`.
- Under `apps/roam/plugins/`, compare `environments/test/local-mode.test.ts`, `ssh/test/host-connections.test.ts` and `radius/test/channel.test.ts` with `mcp/test/file-servers.test.ts`, `mcp/test/server.test.ts` and `mcp/test/pending-settles.test.ts`. Check who owns the process, which machine sees the request and what happens when a permission disappears during connection.
