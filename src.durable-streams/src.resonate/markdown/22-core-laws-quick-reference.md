# Core laws quick reference

This page is the short path through the Resonate laws. It answers one question:
what must stay true for a durable promise and its task to work? The long form is
[18-laws-of-durable-promises.md](18-laws-of-durable-promises.md). The identifier
grammar and the per-SDK counters are in
[20-deterministic-identifiers.md](20-deterministic-identifiers.md). The two state
machines are in
[03-durable-promises-and-tasks.md](03-durable-promises-and-tasks.md).

The thesis is simple. A promise and a task are one record with two faces. The
laws keep the faces consistent, keep stale workers out, and make replay
deterministic. Every rule below exists to protect one of those three goals.

## Terms used on this page

| Term | Meaning |
|---|---|
| Promise | A durable future value with a permanent identifier. |
| Deadline | The promise `timeoutAt`. The promise settles itself when the deadline passes. |
| Timer promise | A promise with `resonate:timer = "true"`. Its deadline resolves it instead of rejecting it. |
| Task | The executable face of a runnable promise. It carries the lease and the state. |
| Lease | The time-bounded right to run a task. It has a time to live, a process identifier, and a deadline. |
| Heartbeat | A renewal of the lease by the worker before the deadline. |
| Dispatch | A message from the server that tells a worker to acquire a task. |
| Retry deadline | The time when a pending task is dispatched again. |
| Await | A task waits for another promise. |
| Suspend | The task parks and registers callbacks, so it holds no process. |
| Callback | A promise-to-promise edge. When the awaited promise settles, it resumes a task. |
| Listener | A promise-to-address edge. When the promise settles, it sends an unblock message to an external address. |
| Unblock | The outbox message that carries a settled promise to a listener. |
| Client | Any process that sends a protocol request: a worker, an external process, or the execution itself. |
| Branch root | The identifier where the current control path started. The `resonate:branch` tag holds it. |
| Catalogue entry | A named property in the Lean catalogue. `consistent_task_iff_kind_task` says a task exists if and only if the promise is runnable. |

## 1. One record, two faces

The model stores one object per identifier:

```lean
structure Object where
  id      : Ident
  promise : PromiseObject
  task    : Option TaskObject := none
```

Source: `spec/spec/02-abstract/state.lean:155`.

The promise face always exists. The task face exists only when the promise is
runnable. The tag `resonate:target` makes a promise runnable:

```lean
def Tags.otype (t : Tags) : OType :=
  if t.has "resonate:target" then .runnable
  else if t.get? "resonate:scope" == some "global"
      || t.get? "resonate:external" == some "true"
      || t.isTimer then .external
  else .internal
```

Source: `spec/spec/01-protocol/validation.lean:24`.

| Promise kind | Task face | Who settles it |
|---|---|---|
| `runnable` | Present | The worker at the target |
| `external` | Absent | A process outside the server, or the deadline |
| `internal` | Absent | The execution that created it |

A task without a promise is impossible. A runnable promise without a task is
forbidden by the catalogue entry `consistent_task_iff_kind_task`. (A catalogue
entry is a named formal property. This one asserts the task-presence rule for
every state.) The one-row shape is not a storage trick. It removes a state that
no correct run can reach.

The word client below means any of the three actors: a worker, an external
process, or the creating execution.

```mermaid
flowchart TB
  O["Object: one identifier"] --> P["Promise face: always present"]
  O --> T["Task face: present iff runnable"]
  P --> PS["pending / resolved / rejected / rejected_canceled / rejected_timedout"]
  T --> TS["pending / acquired / suspended / halted / fulfilled"]
  P -. "settlement fulfils the task" .-> T
  T -. "runnable requires a target tag" .-> P
```

## 2. The promise machine

The five promise states are:

| State | Who sets it | Meaning |
|---|---|---|
| `pending` | Creation | No result yet |
| `resolved` | Client, or a timer deadline | Success with a value |
| `rejected` | Client | Failure with a value |
| `rejected_canceled` | Client | The caller canceled |
| `rejected_timedout` | Server only | The deadline passed |

Three laws matter most.

**Settlement is final.** A settled promise does not change again. A second
settle request returns the existing record and writes nothing. Source:
`18-laws-of-durable-promises.md`, DP-12.

**Only the server produces a timeout.** The client may set `resolved`,
`rejected`, or `rejected_canceled`. A request for `rejected_timedout` fails with
status 400. Source: `spec/spec/01-protocol/validation.lean:47`,
`impl/server/postgres/resonate.sql:442`.

**The deadline is a required field.** The protocol has no default. The client
sends `timeoutAt`. The TypeScript software development kit (SDK) uses 24 hours.
A local or remote child uses the smaller of its own timeout and the parent
timeout. A detached child may use a larger maximum. A deadline in the past makes
the promise born settled.

**A promise can be born settled.** If the deadline has passed at creation, the
promise is not stored as pending. A timer resolves. A promise that is not a timer
rejects with `rejected_timedout`. If the promise is runnable, the same step
creates its task as `fulfilled`, whatever terminal state it took. Source:
`18-laws-of-durable-promises.md`, DP-6.

## 3. The task machine

The five task states are:

| State | Meaning |
|---|---|
| `pending` | Waiting for a worker |
| `acquired` | A worker holds a lease |
| `suspended` | Waiting for a callback |
| `halted` | Paused, not settled |
| `fulfilled` | The promise settled |

The transitions that keep the machine correct:

| Operation | Allowed from | Result |
|---|---|---|
| `task.acquire` | `pending` | `acquired`, version + 1 |
| `task.release` | `acquired` | `pending`, retry armed |
| `task.halt` | Not `fulfilled` | `halted`, lease cleared |
| `task.continue` | `halted` | `pending`, retry armed |
| `task.fulfill` | `acquired` | Promise settled, task `fulfilled` |
| `task.suspend` | `acquired` | `suspended`, callbacks registered |

A wrong state returns status 409. The server writes nothing.

Two coupling laws hold the faces together:

- A settled promise that is also a task has a fulfilled task. Source: DP-18.
- A fulfilled task has a settled promise. Source: DP-21.

## 4. The fence

A fence is a guarded write. The worker may write a promise only while it holds
the current version of its task.

The request has three fields: the task identifier, the task version, and one
action. The action is `promise.create` or `promise.settle`. On the wire,
`head.version` is the protocol version, `data.version` is the task fence
version, and `corrId` is the request correlation identifier.

The server checks five conditions:

```lean
def taskFence (req : TaskFenceReq) (now : Nat) : H TaskFenceRes := do
  if req.action.targetId == req.id then return { status := 400 }
  if !req.action.targetId.sameOrigin req.id then return { status := 400 }
  match ← readTaskObject req.id now with
  | none => return { status := 404 }
  | some o =>
  match o.task with
  | none => return { status := 404 }
  | some t =>
      if t.state != .acquired then return { status := 409 }
      if o.promise.state != .pending then return { status := 409 }
      if t.version != req.version then return { status := 409 }
      match req.action with
      | .create r => ...
      | .settle r => ...
```

Source: `spec/spec/02-abstract/external.lean:199`.

| Check | Failure | Why it exists |
|---|---|---|
| Target is not the task's own promise | 400 | Self-settlement belongs to `task.fulfill` |
| Target does not have the same origin | 400 | A task cannot write into another workflow |
| Task exists | 404 | The authority must exist |
| Task is acquired and its promise is pending | 409 | A settled promise has no work left |
| Version matches | 409 | A stale worker must not write |

The version is the fence token. It increases on every acquisition. If worker A
holds version 3 and loses its lease, and worker B acquires at version 4, then A's
fence with version 3 fails. A cannot settle a child promise after B takes over.
Source: DP-25, DP-51, DP-52.

The software development kit (SDK) wraps every child create and settle in a
fence:

```typescript
const outer = await send({
  kind: "task.fence",
  head: { corrId: randomUUID(), version: VERSION },
  data: { id: fence.id, version: fence.version, action: inner },
});
```

Source: `impl/sdk/ts/src/util.ts:202`.

A fence is not `task.fulfill`:

- `task.fence` writes another promise in the same workflow.
- `task.fulfill` settles the task's own promise and ends the task.

## 5. The lineage origin

The origin is the root identifier of a workflow. It is the text before the first
colon.

```text
research.1          origin = research.1
research.1:0        origin = research.1
research.1:1        origin = research.1
research.1:0.1      origin = research.1
```

The SDK records three tags: `resonate:origin` (the root), `resonate:parent` (the
immediate parent), and `resonate:branch` (the branch root). The branch root is
the identifier where the current control path started. A local child keeps its
parent's branch. A remote or detached child starts a new branch at its own
identifier. For a root, all three tags are the root identifier.

The origin is a logical scope, not a physical location. It does not name a host,
a region, or a network address. Some backends use it as a storage partition key,
but that is an implementation choice, not the definition. The origin is an
authority scope. It is used in five places.

| Use | Rule | Source |
|---|---|---|
| Identifier validation | The identifier must start with its origin and parent | `types.rs:354-371` |
| Fence scope | A task may act only inside its origin | `external.lean:199-224` |
| Callback scope | Awaited and awaiter share the origin | `external.lean:60` |
| Suspend scope | Every awaited promise shares the task origin | `external.lean:271` |
| Cleanup and grouping | Garbage collection waits for the root, and the console read model uses `origin_id` | `resonate.sql:1271`, `ui.rs:33-35` |

**Callback origin rule.** The awaited promise and the awaiter promise must share
the origin. A task can await only promises in its own origin. The Lean model and
the Rust core return 400 (`origin_mismatch`) when the origins differ. The
single-file PostgreSQL function does not show this check, so that backend relies
on the caller; the protocol rule still applies. A callback cannot wake a task in
another workflow.

The origin prevents five mistakes:

- A task writing a promise in another workflow.
- A callback waking a task in another workflow.
- A task waiting on work outside its workflow.
- A child identifier that pretends to belong to another workflow.
- Deleting a workflow while its root is still pending.

The origin is a scope, not a secret. It stops accidental cross-workflow writes.
It does not isolate tenants.

Two special cases:

- `detached` keeps the parent's origin and uses the identifier
  `origin:d<hash>`. The hash input is the parent's positional identifier
  (`seqid`), so moving the parent changes the hash. The hash is one segment below
  the origin, so recursion does not grow the identifier.
- An explicit `opts.id` breaks lineage. The new promise becomes its own origin.
  Use it for deliberate isolation, not for a normal child call.

## 6. Stable identifiers and replay

The user supplies one identifier: the root. The SDK derives every child
identifier from the root and a counter.

```typescript
seqid(): string {
  return joinId(this.id, `${this.seq}`);
}
```

Source: `impl/sdk/ts/src/context.ts:809`.

```typescript
export function joinId(ancestor: string, segment: string): string {
  const sep = ancestor.includes(ORIGIN_SEP) ? LINEAGE_SEP : ORIGIN_SEP;
  return `${ancestor}${sep}${segment}`;
}
```

Source: `impl/sdk/ts/src/ids.ts:46`.

So a root `research.1` produces this tree:

```mermaid
flowchart LR
  R["research.1"] --> C0["research.1:0"]
  R --> C1["research.1:1"]
  C0 --> G0["research.1:0.0"]
  C0 --> G1["research.1:0.1"]
  R -. "same origin" .-> C0
  R -. "same origin" .-> C1
  R -. "same origin" .-> G0
```

Within one parent context, the integer segment gives the mint order: `root:0`
was minted before `root:1`. It does not give a global order. `root:2` and
`root:1.0` are in different contexts. It does not give time: a create can arrive
later or out of order. Text sorting is not numeric sorting, so parse each segment
as a number.

The counter increases on every durable call. The five kinds are:

| Call | What it creates |
|---|---|
| `run` | A local child promise. It runs in the current worker. |
| `rpc` | A remote child promise. It runs at the target. |
| `sleep` | A timer promise. |
| `promise` | A latent external promise. |
| `detached` | A new branch root under the same origin. |

The base differs by SDK; TypeScript starts at 0 and Python starts at 1. The
function name is not in the identifier. It is in the promise data. A change to
the function body is safe.

On replay, the worker runs the function from the start. The same calls happen in
the same order and make the same identifiers. The server already has those
promises. `promise.create` is idempotent, so it returns the existing record:

```sql
IF FOUND THEN
  RETURN jsonb_build_object('status', 200, 'promise', _promise_json(p, p_now));
END IF;
```

Source: `impl/server/postgres/resonate.sql:393`.

If the child promise is settled, the SDK returns its stored value and does not
run the function again. If the child is pending, the task waits.

```mermaid
sequenceDiagram
  participant W as Worker
  participant S as Server
  W->>S: task.acquire
  S-->>W: task version 4
  W->>S: task.fence version 4, create research.1:0
  S-->>W: research.1:0 created
  Note over W: process crashes
  W->>S: task.acquire (new worker)
  S-->>W: task version 5
  W->>S: task.fence version 5, create research.1:0
  S-->>W: research.1:0 already exists
```

### Moving a durable call

The counter is positional. A moved call gets a different identifier. For a
running execution, that is unsafe.

Suppose the old body is `A B C` with identifiers `root:0`, `root:1`, `root:2`.
The new body is `A C B`. Now `C` asks for `root:1`, which holds `B`'s result, and
`B` asks for `root:2`, which holds `C`'s result. The calls read each other's
values. If no promise exists at the new identifier, the call runs again, and an
external side effect can happen twice.

| Change | Safe for a running execution? |
|---|---|
| Change the function body, same call order | Yes |
| Append a call at the end | Yes |
| Insert a call in the middle | No, later identifiers shift |
| Remove a call | No, later identifiers shift |
| Swap or move calls | No, identifiers swap or shift |
| Move a call with descendants | No, the descendants take the new prefix |
| Move a detached call | No, the hash input changes |
| Give a call an explicit identifier | Only that call is pinned, and later calls can still shift |
| Start a new root identifier | Yes, it is a new execution |
| Register a new function version and start new executions | Yes, old tasks keep the old version |

The promise data stores `{func, args, version}`. Register a version at the top:

```typescript
public register<F extends Func>(name: string, func: F, options?: { version?: number }): ResonateFunc<F>;
```

Source: `impl/sdk/ts/src/resonate.ts:240`.

The worker calls `registry.get(func, version)` on replay. Source:
`impl/sdk/ts/src/computation.ts:91`. Children do not inherit the parent version;
each call chooses its own. Keep each old version registered until its last task
finishes, and start new work on the new version.

## 7. Edge cases that make it work

| Edge case | Law | What happens |
|---|---|---|
| Two callers create the same identifier | DP-1 | The second create returns the first record. Nothing is overwritten. |
| A caller settles a settled promise | DP-12 | The settle returns the existing record. Nothing changes. |
| A caller settles after the deadline | DP-8 | The deadline wins. The late settle writes nothing. |
| A promise is created after its deadline | DP-6 | It is born settled. A timer resolves; a normal promise rejects timed out. |
| A timer reaches its deadline | DP-15 | It resolves. A normal promise rejects with `rejected_timedout`. |
| A settled promise still has a task | DP-18 | The task is fulfilled in the same step. |
| A stale worker tries to write | DP-52 | The fence or fulfill sees an old version and returns 409. |
| A lease expires | DP-51 | The task returns to pending with a retry deadline. The version does not change. |
| A worker heartbeats with an old version | DP-52 | The heartbeat is ignored. The request still returns 200. |
| A suspend names a settled promise | DP-29 | The task does not suspend. The server returns 300 and the worker continues. |
| A suspend names no promise, itself, or a duplicate | DP-28, DP-40 | The request fails with 400. |
| A callback is registered on a settled promise | DP-35 | The callback does not block. The worker reads the settled value. |
| A callback names a promise in another origin | DP-34 | The model and the Rust core return 400. No edge is written. |
| A listener is registered on a settled external promise | DP-39 | The server returns 200 and writes nothing. A non-awaitable promise gets 422. |
| A task halts | DP-48 | Dispatch stops. The promise can still time out. |
| A halted task continues | DP-49 | It returns to pending with a new retry deadline. |
| An execute message is lost | DP-53 | The retry deadline sends it again. |
| An unblock message is lost | DP-53 | It is not sent again. The listener rows are already gone. |

Three implementation notes:

- Code 300 means the task did not suspend, and the worker continues. A lease
  expiry does not increment the version. The next acquisition does.
- The formal model treats a timer as target-less. The TypeScript SDK adds a
  target only to arm the deadline, and the backends differ. See
  [11-schedules-timers-and-time.md](11-schedules-timers-and-time.md), "Durable
  sleep".
- A promise identifier is idempotent. Reusing it with different arguments returns
  the old promise. The server does not compare the function or the arguments.

## 8. The outbox and delivery

The outbox is the server's durable delivery queue. It is not a log of every
settlement. It has two message kinds.

| Kind | Address | Payload | Consumer | Retry |
|---|---|---|---|---|
| `execute` | A worker target (`resonate:target`) | Task identifier and version | The worker acquires and runs the task | Repeats while the task is pending |
| `unblock` | A listener address | The settled promise record | The listener reacts | One-shot |

The address scheme selects the transport:

| Scheme | How the message travels |
|---|---|
| `http`, `https` | The server sends an HTTP POST to the worker URL. |
| `poll` | The worker holds a Server-Sent Events (SSE) connection. The server pushes the message down it. |
| `gcps` | The server publishes to Google Cloud Pub/Sub. |
| `bash` | The worker is in the server process. It acquires the task and runs the script. |

The order is fixed:

1. The server handles the request.
2. It writes the state change and the outbox row in one transaction.
3. The transaction commits.
4. A separate delivery path sends the message.

Delivery is not part of the request. If the process dies after the commit and
before delivery, the row is still there. An `execute` message repeats through
the task retry deadline. An `unblock` message does not repeat.

A settlement can produce two kinds of message:

- `unblock` for each listener.
- `execute` for each suspended awaiter task that becomes ready. That message
  goes to the awaiter's target, not to the settled promise's target.

A promise with no listener and no suspended awaiter produces no outbox message.

## 9. The laws in ten lines

If you remember only ten lines, remember these:

1. One identifier is one record, with a promise face and an optional task face.
2. A promise with `resonate:target` has a task. A promise without it does not.
3. A settled promise never changes. A second settle returns the old record.
4. Only the server can write `rejected_timedout`.
5. A settled promise that is also a task has a fulfilled task. A fulfilled task has a settled promise.
6. A task version is a fence. A write must present the current version.
7. The origin is the authority scope for fences, callbacks, and suspension.
8. The root identifier is supplied once. Child identifiers come from the parent
   and a counter.
9. Replay works because the counter is deterministic and create is idempotent.
10. Reordering durable calls changes identifiers. It is unsafe for a running
    execution.

## 10. Aha

**Aha:** the fence is not a lock. It is a conditional write with a version. The
server never holds a task locked while a worker thinks. The worker presents a
number, and the server checks it in the same transaction as the write. That is
why a crashed worker cannot block the system, and why a new worker can take over
without waiting for the old one.

The second insight is about replay. The server does not know the order of the
workflow body. It only sees identifiers. The SDK makes replay work by turning
program position into a deterministic number. That is why the call order is part
of the execution contract, like a database schema.

The third insight is about the origin. It is not a foreign key. It is one tag
and one identifier prefix that together give the server an authority scope, a
storage partition, and a cleanup boundary. One small string does three jobs.

## Related documents

- [03-durable-promises-and-tasks.md](03-durable-promises-and-tasks.md): the two
  state machines and the suspend and resume mechanism.
- [18-laws-of-durable-promises.md](18-laws-of-durable-promises.md): the full
  53-law catalogue, the SQL schemas, and the edge-case model.
- [20-deterministic-identifiers.md](20-deterministic-identifiers.md): the
  identifier grammar, the per-SDK counters, and the full move table.
- [11-schedules-timers-and-time.md](11-schedules-timers-and-time.md): timers,
  deadlines, and the durable sleep.
- [07-transports-and-workers.md](07-transports-and-workers.md): the transport
  plugins and how an `execute` or `unblock` message is delivered.
- [12-the-postgres-server-in-one-file.md](12-the-postgres-server-in-one-file.md):
  the SQL functions, the outbox trigger, and the listener gap.
- [04-the-formal-specification.md](04-the-formal-specification.md): the Lean
  machine, the 92 properties, and the TLA+ model.
