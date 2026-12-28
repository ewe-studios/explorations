# Runtime details and the earlier Pi Durable guide

The earlier guide organized the system around Chord, Durable and code mode. That remains a useful way to read the source, provided we separate **replication**, **recoverable execution** and **sandboxed computation**. This chapter covers the implementation details that can get lost in a single end-to-end trace.

For a worked example linking a page to a session worker, see [Chord in Roam](12-chord.md).

## Chord across a slow or changing link

Read `packages/chord/src/host/`, `src/link/` and `docs/design.md`. A contract describes an object type, version, host placement, parameters and members. Resolving a reference involves choosing an instance and route, checking compatibility and admitting the principal. A live reference holds the object and supplies its state. Calling a method can cross a link even when the TypeScript call looks local.

A host address selects where the object should live. A worker can disappear while its logical address persists. The remote protocol distinguishes an unresolved hold from a bound one. When an implementation is replaced, a reference may need to bind again. A matching name alone is insufficient. Version compatibility, the definition fingerprint and host address matter. An incompatible contract can produce `contract_mismatch` and wait for a compatible publication. Compare `host/route.ts`, `host/attempt.ts`, `host/reload-cycle.ts` and `host/revocation.ts`.

Chord's link layer includes binary and text codecs, IPC and WebSocket transports, message validation, heartbeat and ordered delivery even when decompression finishes asynchronously. A slow consumer can force pending changes to accumulate. The protocol uses acknowledgments and a window of messages. One important exception to normal windowing is that the answering host sends pending state for the origin before the call's result or error.

Example: a user renames a session while two earlier changes occupy the window. If the method result overtook the rename, the UI might remove its optimistic name and briefly show the old one. Chord can send the waiting state beyond the ordinary window before the answer. This ordering covers changes committed by the answering host before the answer. It says nothing about an asynchronous job finishing later or an unrelated remote host. Radius's HTTP byte credits are a separate transport mechanism.

Reference lifetime is also distinct from storage. A type can linger briefly after losing its last reference. Roam's local transcript follower deliberately avoids lingering because it could keep a worker alive. Releasing a reference, retiring a document, closing a Harness and deleting a workspace are four different operations.

## What the scheduler serializes

The invariant in [scheduler.ts](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/packages/durable/src/harness/scheduler.ts) is about **decisions**. A callback on the Session line decides and writes a transition. Slow handlers and joins execute off that line. Two model or tool calls can therefore overlap while state transitions remain ordered.

- The live index mirrors committed nonterminal records. A synchronous publication listener updates it. Candidate sets identify tasks needing reservation, cancellation checks or completion. The scheduler need not scan all historic tasks after each commit.
- The ownership tree determines which aborts propagate and which unfinished descendants delay completion. Edges needed by live descendants remain available. A later operation can load a discarded ancestor chain from storage.
- The wait graph records what must settle before a task can continue. The scheduler rejects cycles. `allSettled` waits for the entire set. `any` resumes when at least one ends, with the ended IDs in the wake data. `failFast` requires owned children and marks remaining children for abort after a failure. It still has to account for their cleanup.
- A decision records the keys it observed, including memberships. If a matching change has been admitted but has not published, it waits and reevaluates. This matters when a child has just been created. The parent must not finalize against the earlier empty child set.
- A completed outcome can be held as `completing` while ordinary owned work drains. A cancellation arriving during execution can race with a runtime commit. The serialized end decision makes a queued commit either land before that decision or be rejected.

The registry supplies executable definitions. A record names the task kind and version plus JSON input and checkpoint. An absent definition can block a task as `missing_task`. An installed definition older than the record can produce `task_too_old`. A newer definition needs a valid migration. Reinstalling a compatible extension can let work progress. A running call keeps the implementation it acquired. Subsequent phases resolve against the newer registry. Code reload is therefore neither wholesale cancellation nor automatic migration of arbitrary JavaScript closures.

## Generation now has nine checkpoint variants

The union in [generation.ts](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/packages/durable/src/harness/generation.ts) supersedes the earlier five-phase description. A run selects the relevant branches. It need not visit them all.

| Phase | What the next invocation needs |
| --- | --- |
| `prepare` | Attempt, context construction and any required compaction work |
| `request` | Prepared model request and attempt identity |
| `retry` | Delayed recovery after a retryable request failure |
| `poll` | Existing deferred provider response and next poll |
| `tools` | Assistant entry, ordered child task IDs and pending sequential call IDs |
| `afterTools` | Tool round references plus tasks requested by post-tool hooks |
| `yield` | Candidate answer and tasks deciding whether the run should continue |
| `finish` | Committed answer and settled inputs while after-run work is requested |
| `drain` | Answer and remaining after-run task IDs |

The distinction between `yield` and `finish` is visible to users. At yield an assistant entry exists while the question can still be open. At finish the receipt can already be settled while the conversation remains busy. At drain the host knows which after-run jobs to wait for across a restart.

A tool has its own `call`, `execute` and `parked` checkpoints in `harness/tool.ts`. Before execution it resolves the tool, validates arguments and applies hooks. When execution returns, `output` supplies the model, `structuredOutput` supplies programs and `details` supplies the UI. A chart card, a JavaScript object and a one-line model result can represent one task. This is also why an invalid structured result can break a nested caller even when the model-facing output is readable.

## Storage beyond the public adapters

**JSONL.** In `packages/durable/src/storage/jsonl/storage.ts` the main file is `main.jsonl`. Document and task records can occupy sidecars named by ID. A sequence and ordinal distinguish writes. Sidecar data must precede the confirming main marker. A crash between those steps can leave perfectly readable JSON that has no committed owner. Writable recovery repairs tails. A read-only opener skips unconfirmed data. A parser that concatenates all JSON files will invent state the Session never committed.

**SQLite.** `storage/sqlite/schema.ts` names separate tables for conversations, entries, tasks, submissions, documents and document revisions, with schema, metadata and record ID tables. The adapter in `storage/sqlite/commit.ts` performs the logical writes inside a transaction. Use the transaction's own handle for queries inside it. A second call through the outer queued database can wait on the very transaction awaiting it.

**Roam.** The worker uses `storage/store/`, sharing Chord's store and allocator. Do not assume the standalone SQLite table names describe a Roam database. The server's workspace and permissions records have their own lifetime. Roam coordinates service-level operations spanning stores, such as registering a child agent after creating its Durable anchor, through explicit tasks and reconciliation.

**Memory and clocks.** In-memory storage is useful for conformance tests but cannot survive process loss. Cached model context has a default ten-minute retention in `harness/agent.ts`. A host deadline for a sleeping task, a provider retry time, idle context eviction, the runner's five-minute idle stop and a code mode VM's virtual time are separate clocks. Tuning one does not extend the others.

## Three ways to run code mode

| Sandbox | Placement | Consequence |
| --- | --- | --- |
| `CodemodeSandbox` | Fresh worker thread on Node or Bun | The host can request termination and signal an interrupt while the script computes |
| `RemoteCodemodeSandbox` | Separate Cloudflare Worker using a Durable Object | VM execution crosses a service boundary. The hosting application must provide that service |
| `InlineCodemodeSandbox` | Calling thread | A compute loop can block the caller until it yields or reaches an interrupt budget |

The QuickJS interrupt budget counts polls. On runtimes where a timer cannot run during synchronous computation, a wall clock timeout alone may not interrupt a tight loop. Even a request to terminate a worker does not guarantee every native operation has stopped. See `packages/codemode/src/runtime/vm.ts`, `worker.ts` and `host.ts`. The host's injected capabilities determine the actual external effects. A file operation already sent to another machine is outside the virtual machine.

## Ordered deltas, concurrent text and Automerge

The original comparison asked how Chord could support collaboration without a general replicated-document merge engine. The answer depends on which layer owns the edit.

| Mechanism | Who decides the accepted change? | How a reader catches up |
| --- | --- | --- |
| Chord Delta | Owner of the ordered JSON revision | Apply operations to the matching base, or replace from a current value |
| Durable history | Session committing the document | Read an eligible base and later deltas up to the selected sequence |
| HTML widget state | Server checks proposed operations against shared JSON | Replay unconfirmed local changes over the incoming revision |
| Roam shared text | Text owner orders batches with stable character identities | Follow bounded log rows or load a snapshot and remap pending edits |
| Automerge comparison from the prior guide | Independent replicas can edit and merge changes | Exchange missing changes and reconcile concurrent edits |

Imagine two people viewing `AB`. One inserts X after A. The other deletes B before seeing the insertion. A naive delete of array index one against `AXB` removes X. An ordered Delta replica instead applies the exact edits accepted by its owner on the correct base. The producer still needs a rule for interpreting concurrent intent.

Roam's text implementation gives that rule for the editor. `apps/roam/src/things/text-mutations.ts` uses `articulated` ID lists and CodeMirror text. Insertion names an anchor and fresh IDs. Deletion names an ID range. The delete targets B even after X arrives. A retained tombstone can anchor a later insert. The owner applies mutations in arrival order and can drop unanchorable edits. `text-log.ts` supplies a monotonically numbered window and `text-client.ts` replays local changes. Folding assigns new IDs and checkpoints, so a long-disconnected client may need a fresh snapshot. This is different from indefinitely preserving every replica's causal history.

The earlier Automerge comparison is useful for deciding whether independently edited replicas must merge without a continuously designated authority. The current Roam application uses the mechanisms above. Automerge is a historical comparison, not a dependency of the inspected Roam, Chord or Durable manifests.

## Where the earlier chapters went

The former `src.pi/pi-durable` files matched the [tracked pi_latest snapshot](https://github.com/ewe-studios/explorations/tree/43dbf6dd189ac2e8f25d91de507771b4e75a2afe/pi_latest/markdown). The table maps all fourteen numbered chapters to current treatments. Use the snapshot for exact historical prose and examples. The earlier [CLI guide](https://github.com/ewe-studios/explorations/tree/43dbf6dd189ac2e8f25d91de507771b4e75a2afe/pi/markdown) and [pi-mono notes](https://github.com/ewe-studios/explorations/tree/43dbf6dd189ac2e8f25d91de507771b4e75a2afe/pi-mono) are also retained in history.

| Previous chapter | Current home |
| --- | --- |
| 00 Overview | [One repository and two execution paths](../exploration.md) |
| 01 Architecture | [Workspace dependencies](06-inventory.md) and [end-to-end trace](07-durable-internals.md) |
| 02 Chord concepts | [Objects, references, state and ticks](05-hosts.md) |
| 03 Chord runtime | This chapter, [view loading](08-views.md) and [admission](10-access.md) |
| 04 Durable concepts | [Identities and lifecycle](07-durable-internals.md) |
| 05 Durable storage | [Commit order and adapters](02-storage.md) and the physical layouts above |
| 06 Durable harness | [Registry, agent and worker readiness](04-roam.md) |
| 07 Durable tasks | [Recovery and ownership](03-recovery.md) and the scheduler above |
| 08 Durable generation | Nine checkpoint variants above and [one turn](07-durable-internals.md) |
| 09 Tools and environments | [Execution locations](05-hosts.md) and the three result channels above |
| 10 Code mode | Sandbox placements above and [journal replay](07-durable-internals.md) |
| 11 Data flow | [Send, reconnect and Stop](04-roam.md) |
| 12 Cross-cutting concerns | [Recovery limits and telemetry](03-recovery.md), [authorization](10-access.md) and [tests](../spec.md) |
| 13 CRDT comparison | The comparison above and [shared text persistence](05-hosts.md) |
