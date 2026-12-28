# Inside one Roam session, from a question to a recoverable answer

Imagine asking Pi to compare two services, assigning each to a different agent and closing the laptop while both agents work. When you return, three things can happen independently. The page reconnects to the right conversation. A worker continues any unfinished work. A model gets the context it needs for its next turn. **Each of those operations reads a different slice of the same session.**

The intuition of a durable stream gets the ordering right. The important refinement is that a Session coordinates **ordered commits over several kinds of state**. A transcript alone cannot tell you whether a tool's external effect happened, whether a second question is waiting in the inbox, or which child tasks a parent is waiting for. You can watch the session's effects as a stream, but the worker recovers from records with identities and current states. It does not replay every token from the start of the chat.

For the closest analogue to a promise, ask **what the caller wants to wait for**. An input has a submission. A unit of executable work has a task. Each can settle independently. The JavaScript promise waiting for either exists only inside the current process.

## One question, several identities

Paths in this chapter refer to [Pi at d5c6ac060b](https://github.com/earendil-works/pi/tree/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb). Short paths beginning with `harness/` or `session/` are under `packages/durable/src/`. Plugin paths are under `apps/roam/plugins/`.

| Identity | What it identifies | How long it matters |
| --- | --- | --- |
| Roam `SessionId` | The session workspace and the worker address | Across visits and worker replacements |
| Durable `ConversationId` | One transcript inside that worker's store | Through many runs, independently for main and child agents |
| Client `requestId` | A particular attempt to submit one logical message, reused on transport retry | Until the caller knows which submission it got |
| `SubmissionId` | The admitted input or write, even if queued | Through placement and eventual settlement |
| `EntryId` | An immutable record such as a question, an assistant call or a tool result | For history, pagination, context and fork points |
| `TaskId` | A schedulable state machine | Across phase changes, sleeps, restarts and settlement |
| `Seq` | The order of a stored commit | Across all records the commit changed |

For example, the first question can be answered by the **second** generation task after the first asked for two tools. A steering message can enter the same run and share the same answer. A chat message to other people may trigger no generation at all. Those cases rule out a one-to-one mapping between user messages, promises, tasks and model calls.

```mermaid
flowchart TD
    S[Session commit order] --> C[Main conversation]
    S --> B[Child conversation]
    C --> E[Immutable entries]
    C --> D[Live state and inbox]
    C --> Q[Input submission]
    Q -->|placed| G[Generation 1]
    G -->|owns| A[Tool A]
    G -->|owns| T[Tool B]
    A --> J[Round joins]
    T --> J
    J --> N[Generation 2]
    N --> F[Answer entry]
    F -->|settles| Q
```

Arrows describe relationships over time. Storage keeps the submission on its own row. It can point to the question entry and, later, the answer entry. It does not contain the entire chain of tool executions.

## Walk through one run at commit boundaries

Take the simpler version of the request first. One agent reads two files and compares them. Assume an idle conversation, parallel execution, no approval gates and no retry. These are logical milestones. Hooks, progress and backend batching can change the number of physical writes.

**1. The page sends the question.** In `sessions/agent-conversation.ts`, the worker derives the author from the authenticated principal. It prefixes the request ID with `sessions:` and the person's ID. Two people who happen to use the same client ID still have distinct requests. The worker resolves the conversation and expands mentions or templates when needed. The normal input goes through the Roam harness. A send addressed to people without mentioning the session's agent goes through `writeChat` instead.

**2. Durable admits the input.** In `harness/submissions.ts`, admission looks up the pair of conversation and request ID. A matching input returns its previous submission. Reusing the ID for another type is an error. Reusing it for a different question of the same type can silently find the old submission, so the client must assign a new ID for new work.

On the ordinary idle path, `appendInput`, `tx.createSubmission` with state `placed`, and `startRun` participate in the same transaction. The question is now visible as an entry, the run knows which submission it owes an answer, and the generation has work to do. A busy conversation can instead record a `queued` submission in the inbox, with no corresponding question entry yet. The later admission boundary places it. A steer can join the next step, while a follow-up waits for another run.

**3. The model streams.** In `harness/generation.ts`, `pi.generation` begins at `prepare`. It resolves the model, context and offered tools and checkpoints a request. The same task can move to `retry` or `poll`. A provider stream produces many updates inside a phase. `harness/partial-changes.ts` accumulates changes for `pi.live.generation.message`, including changes to streamed JSON tool arguments. The partial text is mutable display state. The completed assistant message becomes a transcript entry. Ordinary tokens have no task IDs.

**4. The assistant requests two tools.** The tool-round transaction appends the assistant message, creates task IDs, places slots in `pi.live.tools` and changes the generation to `waiting`. Its checkpoint records the assistant entry and tool IDs. Its join policy is `allSettled`. The scheduler can find this wait after a crash. In sequential mode only the first tool initially has a task. The remaining call IDs occupy pending slots until their turn. Even tool calls are therefore not all materialized as tasks at the instant the model emits them.

**5. Results come back.** The tools can finish in either order. Their task outcomes and the transcript's result entries serve different readers. `roundSlots` reads the result references in assistant call order. `endToolRound` evaluates controls, possible handoff, queued work, and the turn limit. On the ordinary continuation path another generation takes over. A failed tool can be evidence for the next model response. It need not reject the whole run.

**6. An answer settles the input.** The successful input record now has `status: "done"` plus `entry` and `answer`. A terminal failure can instead be `unanswered` with a reason. The user can read an answer while other work still exists, for example a background compaction. Waiting for an input, waiting for an individual task and waiting for idle answer different questions.

The recovery interface follows directly from those identities. Here `harness` is a reopened, writable Harness and `savedId` is the submission ID saved by the host. This fragment reads the final answer by reference.

```typescript
const receipt = await harness.submission(savedId, context)
if (!receipt) throw new Error("Submission missing from this store")
const settled = await receipt.wait(context)
if (settled.type === "input" && settled.status === "done") {
  const answer = await root.commit(
    tx => tx.entry(AssistantEntry, settled.answer), context
  )
  console.log(answer?.model)
}
```

This assumes `root` is the original conversation and `AssistantEntry` is imported from `@earendil-works/pi-durable`. If a crash happened before the client received the ID, resubmitting the same logical input with its original request ID recovers the receipt. Losing the promise alone has no effect on the stored work.

## Promise.all, durable joins and questions for a person

Three mechanisms look similar in source because all involve waiting.

| Mechanism | Lives in | What survives process death |
| --- | --- | --- |
| `await Promise.all([a, b])` | JavaScript runtime | Whatever the operations independently stored |
| A task returns `waiting` with `on` and a join policy | Task record and scheduler | Child IDs, policy and parent checkpoint |
| A task sleeps on a signal or deadline | Task record and signal state | Wake condition and data needed by the next phase |

A JavaScript `Promise.all` returns values in input order and rejects on the first rejection. It does not automatically cancel siblings. Durable supports `allSettled`, `any` and `failFast` as explicit task policies. They govern scheduling and task outcomes. A tool returning an error to a model can itself have successfully completed the task of producing that result.

The distinction is clearest in [example 42, parallel children](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/packages/durable/test/examples/42-parallel-children.ts). The parent starts two calls with `wait: false` and stable keys `a` and `b`. It returns a wait on their task IDs with policy `any` and saves which IDs are done. B finishes first. The parent re-enters execution, finds the same calls by key, adds B to its checkpoint and waits on A. Only once both are finished does it use `Promise.all` to retrieve both results. The checkpoint and keys did the recovery work.

For a question **from** the agent to a person, consider two distinct designs.

- A model can simply end its response with a question. The user's reply is the next input. Nothing has to keep a task asleep.
- If progress depends on a particular approval or answer, the application can keep a task sleeping. [Example 39](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/packages/durable/test/examples/39-ask-a-person.ts) stores an answer signal key, a four-hour deadline and the next phase. The host sends a typed signal to the task ID. The resumed phase reads the signal or handles expiry. A late answer can be refused. The example uses an in-memory inbox for presentation. A production host that must redisplay the question after restart also needs to persist or reconstruct the prompt.

See the [scheduler implementation guide](11-runtime.md) for the exact join rules. These examples use memory storage to demonstrate scheduling. A process-recovery experiment needs persistent storage and the same task definitions on reopen.

## What attaching a document actually does

Three operations here are easy to conflate. **Creating** a state document gives an application a durable place to keep JSON. **Attaching** a watch gives a reader an initial value and future revisions. **Attaching a file to a message** is a separate Roam upload workflow.

### From a definition to a live draft

Imagine the comparison has a small checklist that must survive reopening and fork correctly. This illustrative extension code uses a writable conversation `root` and the Chord cancellation and telemetry `context`.

```typescript
import { defineDoc } from "@earendil-works/pi-durable"

const Audit = defineDoc<{ done: string[], summary: string }>({
  kind: "review.audit",
  version: 1,
  scope: "conversation",
  history: "rewindable",
  fork: "asOf",
  initial: () => ({ done: [], summary: "" }),
  checkpointWhen: (_value, _ops, info) => info.deltasSinceBase >= 31
})

await root.commit(async tx => {
  const audit = await tx.doc(Audit, root.id)
  audit.done.push("service-a")
}, context)
```

The definition is a typed token and a set of policies. It does not allocate state by itself. `session/transaction.ts` resolves the address using kind, scope, owner ID and an optional family key. `tx.doc` opens a draft, initializing absent state on first acquisition. Two acquisitions of the same active address in one transaction share the draft promise. The draft cannot safely escape the callback. After preparation the tracker owns the revised value.

A session document can hold state shared across conversations. A conversation document follows that one conversation's history and fork policies. A task document is suitable for private execution data such as the journal for a single code-mode call. A document's logical address is reusable. Retiring and recreating it produces a fresh document ID, so its old lifetime remains distinguishable.

### Why a watch cannot miss the next write

Suppose a reader first fetched the checklist, then subscribed. The second service could finish between those calls, leaving the reader stuck with a stale checklist. `SessionImpl.#attachDocument` in `session/session.ts` queues the load and observer installation as **one job** on the mutation line. The change is either in the initial value or arrives after attachment. Watching an absent document returns `undefined`. Watching does not create the checklist.

The current incarnation stays pinned in the Session cache while observed. A retirement reports the last observed value and a retirement marker. A later incarnation at the address appears as a root replacement. Detaching releases the pin. The default retention of unused, unattached documents is ten minutes. Eviction discards an in-memory tracker, leaving stored state available to reload. Deferred changes are flushed before dropping their tracker.

### How the diff reaches storage

A change to the checklist can be expressed as a small Chord Delta operation. These are illustrative legal batches, starting from an empty checklist. An implementation can choose a different equivalent batch.

```json
[
  ["p", ["done"], 0, 0, ["service-a"]],
  ["a", ["summary"], "A passed. "],
  ["a", ["summary"], "B failed."]
]
```

The first operation splices the array. The other two append text. The resulting value is `{"done":["service-a"],"summary":"A passed. B failed."}`. The operation vocabulary also supports setting or deleting a field, truncating text, reordering an array and replacing a root.

- **Produce.** `packages/chord/src/delta/tracker.ts` tracks a mutable draft against an immutable base. Preparing a change produces both the new value and operations. When all writes to a property are `appendText` calls, it can join the new fragments without comparing the complete old and new strings. `partial-changes.ts` uses this for appropriate streamed argument changes. Chord also has a structural comparison path in `delta/diff.ts` for comparing two values.
- **Store.** The initial value needs a complete base. Later changes can use deltas. The definition's `checkpointWhen` can choose another base. The example above chooses one on the next change after 31 deltas. A version change also requires a base. This is a document storage optimization, separate from the task checkpoint that describes which phase to execute.
- **Read.** Roam uses `StoreStorage`. In `packages/durable/src/storage/store/documents.ts` the owner and namespace locate the record. Example namespaces are `session`, `conversation:42` and `task:87`. The engine loads the most recent eligible base and applies subsequent deltas through the requested sequence. History at a prior sequence requires a rewindable document.
- **Observe.** The tracker adopts the prepared change on publication. A replica can use `applyImmutable` against the corresponding previous revision, sharing untouched structures. A batch assumes the correct base and order. This mechanism by itself provides no merge rule for concurrent disconnected editors.

The built-in definitions show why the right checkpoint interval depends on the data. `pi.agent` keeps rewindable bases on each change. `pi.inbox` takes a base when empty. `pi.live` takes one when no generation and no top-level or nested tool slot is running. This avoids copying a growing stream into repeated large bases and leaves a small base after the work ends. The trade-off is a potentially long delta chain during a long-running tool.

Deferred progress can reach a watch before storage. A crash may lose the latest text fragment. The transcript's stored entries and the scheduler's decisions remain the recovery authorities. A UI should never infer that a tool succeeded merely because the last visible progress line said “done.”

### When the user attaches a file

`transcript/uploads.ts` tracks browser upload chips. A pending send can leave the composer visually while waiting for the uploads. At this point the send can still exist only in the page. Successful uploads become file mentions. Failed uploads block the send. The worker expands mentions for the agent when it handles the submission. A user-editable Markdown document in Roam has yet another mechanism, its shared text session and log. See the [three storage paths](05-hosts.md) and [interactive widget state](08-views.md) for the differences.

## How a child gets its own thread

**Branching history and scheduling independent work are two decisions.** A fork picks an entry in a visible transcript. Ownership determines what can stop the new work. There is no requirement that a new conversation allocate an operating-system thread or a separate worker.

Assume the first service was checked at entry E, and the second was checked later. When forking at E, `session/forks.ts` resolves the entry and its commit sequence. It can follow an inherited entry into the ancestor that actually owns it. The child sees the visible prefix through E and appends independently. The fork selects document copies by policy.

| Policy | What the child would see |
| --- | --- |
| `asOf` | The checklist at E, containing only the first service, assuming its update committed by E |
| `current` | Both services if the parent already checked both when the fork was created |
| `initial` | No copied checklist. First acquisition uses the initializer |

Copied documents receive fresh IDs. `pi.agent` follows the historical choice, `pi.provider` gets a fresh provider identity, and the child does not inherit a running model request or the parent's inbox. Forking does not copy the filesystem. Two agents pointed at the same folder can edit the same files.

### Roam's actual spawn protocol

The [spawn tool](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/subagents/tool.ts) and [message tasks](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/apps/roam/plugins/subagents/tasks.ts) use three cooperating records.

1. The main agent chooses a fresh context by default. With `context: "fork"`, `forkPoint` finds the newest visible entry before `pi.live.run.first`. With no eligible entry it falls back to fresh. The new task instruction is supplied separately, so the child avoids inheriting the current delegation round.
2. A single Durable commit creates a background **anchor** task, the child conversation owned by the anchor, and its first **carrier** task. The anchor requests completion immediately. Durable can keep it in `completing` while its owned work remains. Stopping the main foreground run alone need not stop this background agent.
3. The worker registers the agent through Roam's session object. The carrier waits for registration and applied settings. An unsuccessful registration triggers anchor cleanup. A carrier-derived request ID keeps the fast submit path and the recovery path from admitting the initial instruction twice.
4. The carrier receives a settlement signal. A waiting script gets the result directly. Otherwise the carrier can send an answer back as an input to the sender. `DeliveredDoc` records what each sender already received. A one-shot child is archived after answering. A subsequent message can use a new carrier.

The important boundary is between the first Durable transaction and registration in the rest of Roam. They are separate operations. Waiting for settings and tracking delivery explicitly allow the system to resume across that boundary.

## Reopening the page after 10,000 entries

**Roam normally starts with the newest 50 entries, the preceding entry's ID when present, and built-in conversation documents.** It can load earlier pages or fill gaps separately. The server has no need to send every entry merely to display the current conversation.

```mermaid
sequenceDiagram
    participant P as Page
    participant S as Roam server
    participant W as Session worker
    participant H as Durable Harness
    participant D as Worker store
    P->>S: Hold AgentConversation for session and conversation
    S->>S: Check live SessionAccess
    S->>W: Route hold to selected worker
    W->>H: Observe conversation by numeric ID
    H->>D: Read bounded tail and built-in state
    H-->>W: Initial view and subscription
    W-->>P: Projected view via server
    P->>W: Request earlier entries via server
    W-->>P: Page of entries and more flag
    H-->>W: Committed revisions
    W-->>P: Updated view via server
```

**Routing.** `sessions/contract.ts` declares `AgentConversation` with both a session and a conversation key. `plugins/harness/contract.ts` under `apps/roam` represents the latter as the decimal spelling of the Durable ID. A key alone cannot select a store. The server uses the authenticated caller and `SessionAccess` to admit the route to `Session({ session })`. A permitted reader can still lack permission to send.

**Reopening.** A live worker can satisfy another hold. An idle worker that has exited can be started against the same session directory. `apps/roam/plugins/harness/runtime.ts` opens `StoreStorage` on the worker's Chord store, opens the Harness and ensures the root exists. Resumption waits for the worker's held session objects, installed parts and settings. A previous report of runnable work or an armed wake can cause `sessions/start-pass.ts` to start the worker even before a reader visits. The page is not the scheduler.

**Following.** `sessions/agent-conversation.ts` shares a local `Followed` object across readers of the same conversation. It calls `observeConversation` without overriding the window. `harness/view.ts` attaches on the Session line and scans up to 51 entries to return the newest 50 plus the `before` marker. The live window grows to 100. At 101 it shrinks to the newest 50. The generic Durable API also allows a `from` hint. This particular Roam attachment takes the default path.

**Paging.** `transcript/conversation-model.ts` merges the live window through `ConversationTranscript`. Earlier history and missing ranges can load in pages of up to 100 entries. The client can retain rows after they leave the server's live window. It remerges the newest view when an older request completes. Images travel as references with separate byte retrieval. A connected reader can thus see more than 100 rows without every live update carrying that entire history.

**Model context.** The page's 50-entry initial window has no authority over the next model prompt. `harness/context.ts` builds the provider-facing history according to transcript boundaries, resets and compaction. The scheduler reads task state to decide what to execute. Neither operation is limited to the rows currently visible on screen.

## Where code runs and what survives a restart

The feature is called **code mode**, exposed as `codemode`. A model can express loops, joins, filters and conditional calls in JavaScript, instead of asking the host to feed the full output of each intermediate tool back through another model turn.

| Layer | Execution location | Responsibility |
| --- | --- | --- |
| Page | Browser or native web view | Render, compose, hold references and request data |
| Roam server | Machine running the selected Pi | Admit callers, route links, supervise worker access |
| Session worker | Separate process on that machine | Run Durable, invoke providers and host tool implementations |
| Code mode | QuickJS WebAssembly in a worker thread for this host | Run model-written JavaScript with injected capabilities |
| File or shell operations | [Local Node, local daemon, SSH or enrolled Radius machine](14-env-mcp.md) | Perform actual filesystem and command operations |
| Model inference | Configured provider endpoint | Produce assistant text and tool calls |

A script does not get Node filesystem access just because its worker lives on a machine with a checkout. It can use the APIs exposed to it. A remote working location can move a shell command to a second machine while the orchestration, storage and script remain on the Pi host.

Here is an illustrative script for a main agent with the Roam subagent tool enabled. It asks two read-only agents for summaries. The script waits for both and presents one combined result.

```javascript
const services = ["billing", "search"]
const reports = await Promise.all(services.map(name =>
  tools.pi__subagents__tools__spawn({
    name: "review-" + name,
    task: "Read " + name + "/README.md and identify its startup command.",
    tools: ["read"],
    once: true
  })
))
text(reports)
```

Suppose search finishes first and the worker dies before billing finishes. **The JavaScript heap is gone.** The [Durable code mode implementation](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/packages/durable/src/codemode/codemode.ts) makes reconstruction possible.

1. `pi.codemode.run` stores the starting data before execution. The VM uses a controlled clock and seeded randomness. A nested call uses a stable key formed from `c` and the VM call ID.
2. `pi.codemode.journal` records results in **delivery order** before handing them to the VM. It records IDs, clock values and acknowledged call counts. Nested tool results live in `NestedCallDoc`. The journal retains outcomes for globals that otherwise have no record.
3. A restarted VM re-executes the script and receives the recorded deliveries in the original order. Search can be delivered first even though `Promise.all` returns billing first in the final array. Stable keys find existing nested calls. Each call's own replay policy still determines what happens to interrupted external work.
4. If every outstanding call has parked, the enclosing code-mode task can park on those task IDs with policy `any` and release its VM. On wake the script reconstructs control flow again. Version or VM fingerprint mismatches, expired deadlines or divergent calls can stop replay with an error.
5. Once the outcome has been stored, a rerun can return it directly. The run and journal documents are task-scoped. They are not an everlasting second transcript.

There is a cost. A large fan-out creates real child work, journal writes, provider charges and possibly filesystem contention. The script can reduce model context by filtering data locally, but it cannot make external effects atomic. For a simple pair of reads, direct tools can be enough. For a directory traversal with conditional follow-up reads and a compact final report, local control flow can avoid many model round trips.

## Trace a failure without guessing

| Symptom | First question | Source or test |
| --- | --- | --- |
| Send vanished after refresh | Did uploads finish and did the worker admit the input? | `transcript/uploads.ts` and `sessions/agent-conversation.ts` |
| Input appears twice | Did both sends use the same person, conversation and request ID? | `harness/submissions.ts` |
| A live fragment vanished | Was it only deferred progress? | `packages/durable/test/harness-deferred-progress.test.ts` |
| The child answered but no new message arrived | Did a waiting script already take delivery? | `subagents/tasks.ts`, `DeliveredDoc` |
| A long transcript appears short | Is there a `before` marker or gap? | `packages/durable/test/conversation-transcript.test.ts` |
| The worker restarted during nested work | What was journaled, parked or already settled? | `packages/durable/test/codemode-park-restart.test.ts` and `harness-nested-tools-restart.test.ts` |

The practical rule is to identify **the durable fact that must still be true after the process disappears**. For a question, look for the submission and its entry references. For unfinished work, look for a task, checkpoint and wake condition. For the current display, look for the conversation window and documents. For a script, look for the journal and its nested calls. That distinction explains how a single session can support all four without preserving the original JavaScript process.
