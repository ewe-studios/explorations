---
location: /Volumes/MacSSD/GitSources/src.pi-ai/pi
repository: git@github.com:earendil-works/pi.git
explored_at: 2026-12-28T11:09:09Z
revision: d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb
language: TypeScript, TSX, Rust, Swift, C#
license: MIT
---

# Pi from the terminal to Roam

Suppose Pi is editing a file when you close the window. In the terminal, a saved session gives you the branch of the conversation to continue. In Roam, the window is a client. A worker can finish the edit while the window is gone. If the **worker** dies, Pi Durable consults the saved task and the tool's replay policy before deciding what to do next. Checking the file may still be necessary.

That difference explains the structure of [this checkout](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb). Two execution paths share model access and tool infrastructure. The CLI builds on the in-process agent loop. Roam hosts a separate, persistent scheduler inside a Chord application. The npm manifests here carry version **1.12.0** under `@earendil-works`. The commit above identifies the exact code, including experimental Durable APIs.

```mermaid
flowchart TD
    CLI[pi CLI or SDK] --> Session[AgentSession]
    CLI --> TUI[pi-tui]
    Session --> Loop[pi-agent-core]
    Session --> Tree[JSONL session tree]
    Loop --> AI[pi-ai]
    Browser[Browser or desktop web view] -->|Chord link| Server[Roam server]
    Server -->|IPC| Worker[Session worker]
    Worker --> Harness[pi-durable Harness]
    Harness --> AI
    Harness --> Store[StoreStorage on worker Chord store]
    Harness --> Env[Local or remote ExecutionEnv]
    AI --> Providers[Model providers]
```

## Reading paths

### Follow a request

- [Local and cloud deployment](markdown/16-deployment.md) maps every package and follows one request from a phone through a Mac to a Linux machine and a hosted model.
- [Roam from Send to the transcript](markdown/04-roam.md) follows one request across processes, including reconnect, Stop and archive.
- [Chord in Roam](markdown/12-chord.md) explains how a page reaches a worker, follows changes and recovers a live reference. It also covers backup and restore.
- [Inside one Roam session](markdown/07-durable-internals.md) follows one question through submissions, promises, task joins, document diffs, forks and recovery. Start here for the detailed execution model.

### Understand execution and recovery

- [Durable state and storage](markdown/02-storage.md) explains what a commit guarantees and what a watcher can see before a flush.
- [Durable execution and recovery](markdown/03-recovery.md) traces a tool round, interruption, timers, replay, subagents and code mode.
- [Environments and MCP](markdown/14-env-mcp.md) identifies the host behind a command, persistent terminal or external tool and shows which credentials it uses.
- [Models, schema and telemetry](markdown/15-models-telemetry.md) traces account selection and separates stored execution history from optional spans.

### Open and share a workspace

- [Chord, Roam plugins and native clients](markdown/05-hosts.md) traces access decisions, installation, collaborative editing, deployment and tests.
- [What executes an app or product](markdown/08-views.md) compares native WebViews, React apps, interactive widget iframes, file previews and separate web services.
- [Sharing and URL registration](markdown/09-sharing.md) traces Radius registration, invitations and a forwarded development server on port 5173.
- [Authentication and authorization](markdown/10-access.md) follows sign-in, role inheritance, group precedence, method grants, elevation and revocation.

### Compare the terminal and find source evidence

- [Terminal agent, providers and sessions](markdown/01-terminal.md) follows a prompt through model selection, tools, rendering and context reconstruction.
- [Agent, coding-agent, TUI and evals](markdown/13-cli-evals.md) follows the same task through both clients and shows what an evaluation can establish.
- [Runtime details and migration map](markdown/11-runtime.md) covers Chord flow control, generation phases, scheduler decisions, concurrent editing and the fourteen earlier Durable chapters.
- [Workspace and plugin inventory](markdown/06-inventory.md) links each package, app and shipped Roam plugin to the exact source revision.

## Which object owns the state?

| Question | Terminal | Roam |
| --- | --- | --- |
| What did I say? | Entries on the current SessionManager branch | User entries in a Durable conversation |
| What runs next? | Agent loop and in-memory queues | Stored tasks, inbox and wake conditions |
| Who chooses tools? | AgentSession and loaded extensions | Worker harness parts, active selections and access to things |
| Where does an edit run? | Tool implementation for the selected working directory | Environment resolved for the conversation, potentially over SSH |
| What can I reopen? | Session history, including alternate branches | Session workspace with a root conversation and potentially several child conversations |
| Who draws it? | Interactive mode and pi-tui | Transcript plugin on a page served by Roam |

A **Roam session** is a workspace with an agent and a worker address. A **Durable Session** coordinates storage for conversations and tasks. A **provider session ID** is a cache and affinity key. A new browser tab need not create any of these. A fork can create a new provider identity without creating a new worker.

## Source boundaries

The root `package.json` wires npm workspaces, including three extension examples. `packages/` contains the libraries and coding CLI. `apps/` contains Roam and its two native hosts. `scripts/` drives checks, builds and tests, `nix/` supports reproducible packaging, and `.github/` contains automation. Read [the verification guide](spec.md) for reproducible source checks.

This guide supersedes `pi-mono`, `pi` and `pi_latest`, including the intermediate `src.pi/pi-durable` split. Older discussions of Mom, Slack, Pods and the standalone Web UI describe packages absent from this checkout. Roam's page has its own plugin architecture. The old [third-party extension catalog](markdown/13-extensions-index.md) remains as historical context. Its projects have independent release cycles. The sibling `pi-durable-cloudflare` repository is outside this monorepo, which itself includes a Durable Object storage adapter.
