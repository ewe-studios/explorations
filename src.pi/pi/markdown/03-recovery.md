# How Durable resumes a run

A submission is the receipt for an input or write. A run may span many turns. Each turn can fan out into tool tasks. A client waiting for one receipt can disconnect while the entire task tree continues.

## Trace a single request

The following TypeScript fragment assumes a writable Harness, a configured root conversation and a Chord `context`. Keep the same ID on a transport retry of this logical request. Allocate another ID for a new request.

```typescript
const draft = {
  type: "input",
  content: "Check the build and summarize any failures.",
  requestId: "ticket-42-check-1",
} as const
const submission = await root.submit(draft, context)
const outcome = await submission.wait(context)
```

1. `src/harness/submissions.ts` and `inbox.ts` handle admission. A duplicate ID resolves to the original submission. While busy, the default follow-up waits for the run to finish. Steering reaches the next step. A caller needing an idle conversation can choose `whenBusy: "reject"`.
2. `generation.ts` prepares the model, context, prompt and offered tools. The registry resolves stored names against installed implementations. Selection at preparation fixes the request. A later tool phase may observe changed settings, environment or extensions.
3. A generation that requests a tool persists intent before executing it. `tool.ts` handles the call as a child task. The generation waits for results and the next generation receives the expanded transcript. A final answer settles the input with a reference to its assistant entry. Inspect an `unanswered` outcome for its reason.
4. `maxTurns` counts tool rounds. The last permitted round still executes its tools. Hitting the limit can therefore leave real effects despite an unanswered submission. After a failed run queued inputs normally wait for new input. `afterFailedRun` can instead continue or withdraw them.

## Checkpoints and ownership

```mermaid
stateDiagram-v2
    [*] --> Pending
    Pending --> Running: scheduler claims phase
    Running --> Pending: next phase
    Running --> Waiting: join children
    Waiting --> Pending: join satisfied
    Running --> Sleeping: deadline or signal
    Sleeping --> Pending: wake
    Running --> Completing: outcome with owned work
    Completing --> [*]: owned work drains
    Running --> [*]: settle
```

This is the normal scheduling path, simplified from `src/harness/task-graph.ts`. A checkpoint stores data needed by the next phase. It cannot preserve a JavaScript stack. Waiting describes a dependency on tasks. Sleeping describes a deadline or signal. Ownership determines cleanup. A generation owns its calls, a call can own a child conversation, and abort propagates to owned work. A task created with `abandonOnRestart` is aborted when the next scheduler finds it live.

`Harness.open` prepares recovery. `resume()` starts scheduling and submitting or waiting can also start it. Cancelling a Chord context used for a wait cancels that wait alone. Use an explicit abort to stop work. A clean close can leave pending work for the next opener.

## Crash decision table

| Last known state | Next action |
| --- | --- |
| Provider request interrupted by process death | Preserve the available partial answer as aborted, charge a retry attempt, back off or finish interrupted |
| Deferred provider response already issued | Poll the existing handle again instead of submitting a second request |
| Tool executing with default unsafe replay | Return an interrupted error and committed output. Inspect the external system before retrying |
| Tool executing with `replay: "safe"` | Re-enter execution using committed state. The tool author must make repetition safe |
| Park already committed | Retain children and wait for the wake condition without rerunning the operation on open |
| Repeated interruption before a new checkpoint | `restartLimit` defaults to five. Expect a terminal failure and report appropriate to the task kind |
| Storage failure | End the Harness and reopen storage to establish what committed |

The provider retry budget and the task restart counter solve different problems. Advancing task state resets the interruption count. A process death can charge every running task, including innocent ones. Inspect `pi.live.generation.retry`, `pi.live.runFailure` and `onReport` together. An intentional close during a request allows resending it without charging a crash.

## Worked example — a build that takes an hour

[Example 40](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/packages/durable/test/examples/40-tool-waits-for-webhook.ts) supplies a fake build service and a webhook. The tool memoizes a key before triggering the build. If it dies after the service accepts the build but before storing the park, replay presents the same key and finds the existing build. Durable cannot deduplicate requests on behalf of a service that ignores the key.

The tool then returns a park with a checkpoint and wake condition. A signal or deadline makes work runnable. Explicit cancellation while parked gives the tool's `cancel` handler a chance to cancel the build. A gate can similarly wait for approval before executing a call. See examples 41–44 for polling, parallel children, subagents and gates.

## Nested calls and code mode

A nested `api.executeTool` call has its own validation, hooks, limits and replay policy. The parent identifies nested calls by position or explicit key. Stable keys matter when the parent might enumerate work in a different order after restart. A replayed parent can recover a completed result or rejoin outstanding work.

`packages/codemode` runs JavaScript in QuickJS compiled to WebAssembly. A Node worker thread isolates execution and the host injects functions the script can call. Durable adds seeded randomness, virtual time and a journal of responses delivered to the script. Re-executing the script against the journal reconstructs control flow. When all outstanding calls park, the VM can stop until they wake. The model sees the script's selected output. The nested task records remain available for diagnosis.

## Host responsibilities

A host passing `onWake` owns the timer. `wake()` describes current activity and the earliest deadline. An evictable host must arrange an external alarm and call `resume()` on wake. [Roam](04-roam.md) keeps a process alive while a deadline is armed. For observability, correlate `pi.durable.submit`, `pi.durable.phase`, `pi.durable.checkpoint` and `pi.durable.replay` through IDs. The built-in telemetry schema excludes message bodies, arguments and results. Put work that must survive a crash in a task such as `afterRun`. An end notification can be lost between commit and callback.
