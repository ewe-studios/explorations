# Chord in Roam, from a browser tab to a session worker

Open one conversation on a laptop and a phone. The laptop submits a question and closes while a tool is running. Three different things can now happen independently. The phone can still receive updates, the worker can finish the tool, and a backup target can remain behind. Each has a different owner and a different definition of progress.

**Chord** supplies typed objects, live references, calls, storage, jobs and synchronization. **Roam** defines which objects exist, who may reach them and where they live. **Pi Durable** records the conversation and drives recoverable agent work. A Chord subscription keeps a view current. A Durable task can outlive every subscription to that view.

This chapter follows the shipped Roam wiring. Paths starting with `src/` or `plugins/` are relative to `apps/roam/`. Chord paths start at the Pi repository root.

## Find the owner before following the call

`src/app.ts` defines the host kinds and caller keys. `src/server.ts` creates the server host, the HTTP listener and the route to session hosts. `src/web/page.tsx` starts the page. `src/worker.ts` starts each session host. These hosts can each serve objects and consume other hosts' objects.

```mermaid
flowchart LR
  Tab[Local browser] -->|WebSocket /chord| Pi[Pi server]
  Phone[Remote browser] --> Radius[Radius relay]
  Pi -->|Outbound host connection| Radius
  Radius -.->|Admitted page channel| Pi
  Pi -->|IPC route for session S| W[Node worker S]
  Pi --> ServerDB[(Server store)]
  W --> H[Harness and Durable]
  H --> SessionDB[(Session S store)]
  H -->|Tool operations| E[Selected environment]
  E --> L[Local machine]
  E --> R[SSH or Radius machine]
```

| What identifies it | What it selects | What can change independently |
|---|---|---|
| Person and sign-in | A caller with a stable person key and a particular sign-in | A second device can be the same person with another sign-in |
| Session ID | The route to `Session({session})` and its data directory | Operating system process and Chord link |
| Session ID plus conversation key | A particular `AgentConversation` inside that session | The active tab, followed range and tool activity |
| Worker incarnation | One greeted instance handling the session | The process can restart under the same session ID |
| Origin and hold ID on a link | A particular path to a live object | Closing and reopening creates fresh transport state |
| Conversation and request ID | A retriable submission in Durable | The call that first asked to submit it may already have ended |

A second conversation within S can therefore have a different transcript yet use the same worker. Selecting an SSH environment changes where a command operates. It does not allocate a new session host. See [Roam's session and transcript lifecycle](04-roam.md) for how the page chooses the address.

## Two people looking at one conversation

1. **Describe the object.** In `plugins/sessions/contract.ts` the versioned `AgentConversation` contract takes `session` and `conversation`. Its `hostAddress` uses only `session`. It declares observable state and operations for history, images, submissions, withdrawal, stopping and configuration. Both ends can check the shape of data crossing the link.
2. **Hold the reference.** `plugins/transcript/conversation-hold.ts` uses `useHeld`. `conversation-model.ts` watches the view. Holding an object expresses continuing interest, so the page can receive changes between method calls.
3. **Admit the route.** In `src/server.ts` follow `host.route(Session, ...)` through `admitRoute`. Reading only `authorize: () => true` would miss the decision. The server can reach its own workers. Workers cannot use this path to hop into another worker. A person's live session access and worker refusals matter before starting a process. Reaching a route still leaves object and method grants to check.
4. **Resolve the host.** The runner starts or reuses a worker. `plugins/runner/worker-process.ts` and `src/worker.ts` use a Node child and IPC. The worker acquires the session process lock before opening SQLite, creates a host with a worker principal and connects to its server parent.
5. **Bind the object.** Chord's `RelayedHold` forwards the hold through the server without constructing a second conversation replica there. At the worker, `plugins/sessions/agent-conversation.ts` uses a shared `Followed` object per conversation. It follows the harness registration and `open.durable.observeConversation`. A replacement harness can become the source of that observation.
6. **Build each person's view.** Shared observation saves repeated work. Caller-specific grants and sender-specific returned items still matter. The worker can present references for images and let the client request their contents. A first binding is a snapshot of the contracted view. The history reader can page farther back separately.

### Who is the worker answering?

`packages/chord/src/remote/host-link.ts` and `provider.ts` distinguish **link role** from **trust**. On the child-facing connection the server supplies the peer identity. A tab cannot name another person in a hold. When the server relays a hold to a session, it can convey the arriving caller and incarnation because the worker sees its parent. A call uses the hold's caller. The caller can be updated for subsequent calls.

In the other direction a worker opening a reference to the server acts as its worker principal. An operation that needs information about a person must carry that information explicitly and the server must decide whether to accept it. Marking a link trusted changes flow control. It never grants the ability to impersonate a person. See [access decisions](10-access.md) for the application rules.

## What crosses the link

```mermaid
sequenceDiagram
    participant T as Tab
    participant S as Server relay
    participant W as Session provider
    participant D as Durable
    T->>S: hold conversation
    S->>W: hold for admitted caller
    W->>D: Observe conversation
    W-->>S: bound with snapshot and grants
    S-->>T: bound
    T->>S: ack applied state
    S->>W: ack
    T->>S: call submit with request ID
    S->>W: call on existing hold
    W->>D: Admit submission
    W-->>S: result or error
    S-->>T: Answer to this call
    D-->>W: Observed conversation changes
    W-->>S: state
    S-->>T: state
    T->>S: release when done
    S->>W: release
```

This is one possible order. Changes already pending when a call completes can travel **before** its answer. The submission answer and the model's final answer are different messages. A rejected JavaScript promise after a disconnect leaves open the possibility that the worker committed the submission. Reconciliation uses the original request identity. A fresh request ID can represent a second question.

Read `packages/chord/src/remote/README.md` alongside `hold.ts`, `provider.ts`, `relay.ts` and `replica.ts` in that directory.

- `bound` establishes a snapshot, available members and a subscription together. `state` advances the replica. `loading`, `failed` and `gone` let the consumer distinguish an unresolved binding, a failure and a lost object. Binding changes must preserve the meaning of a method selected under an earlier grant.
- `ack` tracks applied state per origin. An origin here is a relay-assigned number for a downstream source of work. It has no relation to the browser's URL origin. A slow phone and a fast laptop can use the same worker link without sharing one state window.
- `WINDOW = 2` is the normal allowance of outstanding state messages per origin. Initial bindings and flushing pending state for an answer can exceed it. The provider folds waiting operations per leaf and, past 10,000 operations, substitutes the current value. The relay forwards acknowledgements and leaves folding to the source. A tab can skip intermediate renderings while converging on the current value.
- Calls have a separate concurrency window on untrusted links. Fire-and-forget events can be dropped under pressure. `chord.events.dropped` exposes this loss. An event is a poor place to put the only record of a completed tool.
- Closing the link releases its holds, aborts affected calls and rejects outstanding waits. Committed storage has its own lifetime. The runner can let an idle worker sleep when holds, calls, jobs and other busy conditions clear.

## Three ways work survives a disconnect

### A server job delivers a request to Durable

Look at `src/things/request-delivery.ts` and `plugins/sessions/request-delivery.ts` together. The former starts a keyed Chord `place-request` job via `tx.start`. The job routes delivery to the appropriate session, with retry handling. The latter admits only the server to that delivery object and waits for the worker harness to be ready. The operation then depends on what is being delivered.

| Delivery | What the worker does | What a retry can find |
|---|---|---|
| `raised` or `card` | Submit a write for a `pi.things.request` entry | The original submission indexed by conversation and request ID |
| `wake` | Signal a task with `RequestSettled`, request key and outcome | A delivered or duplicate signal counts as success. An ended task can be gone |
| Input requiring a turn | Submit input with busy and abort policy | The matching admission, even if its earlier reply was lost |

A request card can appear as transcript data. Waking the waiting call can add **zero** transcript entries. The next model turn depends on how the resumed work consumes the answer. These distinctions explain why counting visible messages does not reveal the number of tasks, promises or attempts. [Durable internals](07-durable-internals.md) traces the model and tool side.

### A server index survives worker replacement

`src/files.ts` opens private Node SQLite stores. The server uses `<data>/server/store.sqlite`. Worker S uses `<data>/workers/<S>/store.sqlite`. In `plugins/harness/runtime.ts`, `StoreStorage.open` adapts the worker's Chord store to Durable before `Harness.open`. Chord's table definitions, schema evolution and indexed live reads live under `packages/chord/src/store/`. See `table-evolve.ts`, `read-index.ts`, `window.ts` and `cache-commit.ts` for how committed changes feed selected reads.

The server can list sessions without keeping every worker open. Its summary and a worker's conversation occupy different databases. To understand how the summary stays useful, follow `ctx.incarnation` from `plugins/sessions/own-agent.ts` into `fence` in `plugins/sessions/store.ts`. Assume the stored report is from W1 at sequence 5.

| Incoming report | Decision | Reason |
|---|---|---|
| W1 changes 6 | Apply | Next contiguous change |
| W1 changes 6 again | Behind | Already represented |
| W1 changes 8 | Ask for whole report | Missing 7 |
| Newly current W2 changes 1 | Ask for whole report | New producer needs a baseline |
| W2 whole 1 | Apply | Establish W2's baseline |
| Late W1 whole 9 | Stale | W1 is no longer current |

A whole report here is a replacement **summary**, separate from the transcript, the store commit sequence and Chord's state acknowledgements. `src/current-workers.ts` ignores late closes from displaced workers. `src/route-recovery.ts` holds a restart intent across an unsettled handshake, discards it on a live start and recovers once if that start fails.

### A backup can lag behind a perfectly current tab

`plugins/backup/` is always loaded to manage store outboxes. In this revision the Settings switch is read-only while off and says backups are coming soon. Existing enabled configurations still run, and configuration files can enable `pi.backup.backup` with a target. A remote connection alone provides no assurance of backup.

1. The server store has a target name `server-<device id>`. Each session uploads its own store while its worker runs. `catch-up.ts` starts lagging workers two at a time. A new target needs a full first copy.
2. `store-uploads.ts` and `uploader.ts` maintain progress per target. `packages/chord/src/sync/client.ts` compares the remembered and remote heads, uploads batches from the store outbox and can fall back to a snapshot when history is missing. It checks evidence of a previously accepted upload when an acknowledgement was lost. A divergent head can require reconciliation.
3. `chunked-remote.ts` sends worker data to the server in chunks of up to 1 MiB. The server can identify the session by its worker principal. `folder.ts` uses the selected machine's filesystem. `radius-remote.ts` uses authenticated HTTP to the selected Radius organization.
4. `pause.ts` can drop queued commits after 30 days paused, requiring another full copy. A retrying offline target follows a different policy. `restore.ts` and `carry-over.ts` reconstruct a new Pi and preserve specified setup from its first start. The vault key is excluded. Recovering saved logins needs the recovery key.

Backup covers Pi's stores. A separate repository or running service on a tool machine needs its own recovery plan.

## What actually moves into the cloud?

| Choice | Where the work happens | Source to inspect |
|---|---|---|
| Open Roam directly | Browser renders the page. Node serves it and runs session workers on the Pi host | `src/server.ts`, `src/web/page.tsx`, `src/worker.ts` |
| Reach that Pi through Radius | The Pi opens an outbound WebSocket. Radius routes admitted HTTP and socket channels back to it. The same Pi serves the session | `plugins/radius/remote-link.ts`, `remote-http.ts`, `remote-socket.ts` |
| Select a Radius machine | The server handles relay credentials and the worker gets a scoped connection to the environment. Commands run on the selected machine | `plugins/radius/relay.ts`, `relayed.ts`, `packages/env/` |
| Choose a hosted model | The provider performs inference. Session orchestration remains at the worker | `plugins/radius/gateway-models.ts`, `radius-provider.ts` |
| Choose Radius backup | Remote storage receives synchronized data. Opening a tab still goes to the live Pi | `plugins/backup/radius-remote.ts` |

`packages/chord/src/sqlite/cloudflare.ts` supports Cloudflare Durable Object SQLite in the reusable package. The Roam bootstrap here opens Node SQLite and forks workers. This checkout does not establish a deployment of Roam's sessions to Cloudflare. For forwarded product URLs, see [the view renderer](08-views.md) and [sharing and registration](09-sharing.md). An application's forwarded port, the page's Chord link and the worker's environment connection serve different protocols.

## Evidence to revisit after an upgrade

These are source-level test references. No live Radius account or backup restore was exercised for this review.

| Property to check | Tests |
|---|---|
| Admission before routing and behavior across reload | `packages/chord/test/host/route-admission.test.ts`, `reload-cycle.test.ts` |
| Relay identity, holds and calls | `packages/chord/test/remote/relay.test.ts`, `hold.test.ts`, `calls.test.ts` |
| Shared follow and ordered reports | `plugins/sessions/test/agent-conversation.test.ts`, `store.test.ts` |
| Lost starts, stale closes and sleeping workers | `test/route-recovery.test.ts`, `test/current-workers.test.ts`, `test/worker-sleep.test.ts` |
| Folder backup and restore, optional Radius integration | `plugins/backup/test/e2e.test.ts`, `radius-e2e.test.ts` |

For the laptop and phone example, first check whether the submission exists in the worker store. Then check the phone's binding and grants, the server's latest worker report and the backup head separately. Each can be current while another is behind.
