# Roam from Send to the transcript

A Pi is a named server installation. A session is a workspace on that Pi. Its worker hosts the main conversation and any subagent conversations. A tab holds references to the objects it needs. These lifetimes differ, which is why closing a tab, pressing Stop and archiving a session have different effects.

## Which conversation did I just open?

Read the following files relative to `apps/roam/`.

| Identifier | Scope and use | Source |
| --- | --- | --- |
| Pi name or directory | Selects server, configuration and data tree | `src/bin.ts` and `src/files.ts` |
| SessionId | Selects workspace and worker route within this Pi | `plugins/sessions/session.ts` and `src/server.ts` |
| ConversationKey | Decimal string form of a Durable conversation ID within that worker's storage | `plugins/harness/contract.ts` |
| Person and sign-in | Several devices can represent one person | `src/app.ts` and `plugins/sign-in/` |
| Request ID | Identifies a logical send across retries | `plugins/sessions/agent-conversation.ts` |

Creation in `serveSessionWorkspace` fills omitted choices from nearby defaults, validates the machine and model and makes the session's agent thing in the same server commit. That thing carries the session's agent settings and subagent rows. A scratch directory can be prepared before the commit. The filesystem has a separate lifetime.

The page asks for `AgentConversation` with **both** `session` and `conversation` in `plugins/transcript/conversation-hold.ts`. The server derives the caller from the signed-in link. `SessionAccess` consults the server's records before routing a person to the session. The runner starts a missing worker using the session's directory under `workers/<session id>`. An already running worker can serve another device. Once the Harness opens, `durable.conversation(id, ctx)` looks up the specified conversation. A missing key produces an absent view or a rejected call. It cannot silently switch to the most recently active chat.

## The first send

```mermaid
sequenceDiagram
    participant P as Transcript page
    participant S as Roam server
    participant W as Session worker
    participant H as Durable Harness
    participant M as Provider
    P->>S: Hold AgentConversation for session and key
    S->>S: Check SessionAccess and resolve worker
    S->>W: Relay hold with principal
    W->>H: Observe conversation
    H-->>W: Initial window and documents
    W-->>P: Mapped view via server
    P->>W: Submit parts and request ID via server
    W->>H: Admit input after readiness
    H-->>W: Submission admitted
    W-->>P: Send accepted via server
    H->>M: Request model response
    M-->>H: Stream answer or tool calls
    H-->>W: Publish progress and entries
    W-->>P: View updates via server
```

In `serveAgentConversation` the worker derives the author and constructs `sessions:<person>:<requestId>`. Two people can reuse the same local ID without colliding. Retrying one person's send with that ID resolves to the original admission. The submit method returns `null` on success. The answer arrives through a **separate watch**, so the UI can lose its request connection and later see the answer.

A message addressed to people without mentioning the session's own agent goes through `writeChat`. A later agent input can include a digest of that conversation. Mentions and slash templates may need expansion under the send's readiness deadline. These cases explain why a visible user message need not correspond one-to-one with a model request.

## What the worker waits for

`src/worker.ts` opens the worker host and store. `plugins/sessions/holding.ts` follows its workspace, agent thing and the things agents have been given. In `plugins/harness/runtime.ts` the plugin creates a registry and opens `StoreStorage` over `runtime.store`. It supplies Durable with model lookup, agent settings, environment resolution, a wake callback and error reporting. It installs the base extensions and creates the root conversation.

`plugins/harness/agent-parts.ts` connects the available kinds and interfaces to Durable extensions. The worker waits for a live holding, ready parts and applied settings before resuming unfinished work. A cold submit waits on the same readiness boundary. This prevents a restarted task from racing ahead with a half-built tool selection. The environment is resolved again at use, so moving a session changes where later requests or tools work.

## Reconnect with 10,000 entries

A fresh observer normally reads the **latest 50 entries**, built-in documents and a pointer to the preceding entry. In `packages/durable/src/harness/view.ts`, `loadWindow` scans up to 51 records for this case, keeps one ID as `before` and reverses the tail into display order. The default window grows to 100. Crossing 100 trims it back to 50. A new tab joining an existing worker follow may therefore see a different window length. These are entries, including tool results and markers, not 50 user questions.

1. `plugins/sessions/agent-conversation.ts` shares one local `Followed` object per conversation while readers hold it. It follows the Harness registry across replacement. The public projection uses image references and strips bulky mention expansions and system text. `image(ref)` fetches bytes separately.
2. `plugins/transcript/conversation-model.ts` starts a view watch for its first follower. `ConversationTranscript.merge` combines the latest window with immutable entries already loaded. The page maintains separate subscriptions for transcript items, usage and live updates.
3. Scrolling back or filling a gap calls `entries(query)` in pages of up to 100. A late page is merged against the newest view, so a slow history fetch cannot roll back an answer that just arrived. A targeted jump can leave explicit gaps.
4. The last follower releases the watch. A later connection can hydrate from current state. A fresh client need not download 10,000 entries or replay every token since disconnection.

This bound applies to the transcript window. Document sizes, extra history requests and the context assembled for the provider are separate. A short window in a browser says little about how many tokens the next model request will use.

For the difference between the transcript, Session Info and exported spans, see [tracing a turn](15-models-telemetry.md).

## Stop, disconnect, archive and restart

| Event | Consequence |
| --- | --- |
| Disconnect the page | Releases references. Runnable work or an armed sleep keeps the worker alive |
| Withdraw a queued input | Only its sender may take it back. If the run already took it, withdrawal reports gone |
| Stop the conversation | Aborts the run. Typed queued messages go to sender-specific returns, available once on any of that person's devices |
| Worker becomes idle | The local runner normally closes it after five minutes without holds, calls, jobs or busy work |
| Archive a session | Worker closes Durable, preserving pending work and queued inputs. Restoration can reopen it in a new worker. The terminals plugin separately removes the session’s terminal records and attempts to stop their programs (see `plugins/terminals/host.ts`) |
| Server replaces the runner | Start pass uses reported pending rows to restart sessions with work, up to four starts at once |

`plugins/harness/wakeups.ts` owns the live worker's timer. `plugins/sessions/reporter.ts` passes busy, active and deadline information to the server through `OwnAgent`. Incarnation and sequence checks fence stale reports. `start-pass.ts` reads the stored pending index, including background compaction even if the main conversation appears idle. It does not infer pending work from a badge on the home page.

## Two reviewers in one session

The main agent can start a fresh helper or fork context from before the current turn. Each helper gets a conversation, name, model, location and tool selection. A user can open its tab by conversation key. Changing the tab leaves the worker and store in place.

In `plugins/subagents/tasks.ts` a background **anchor** task keeps the helper independent of the spawning run's ordinary Stop and idle waits. The first **carrier** task starts in the same commit and waits for registration and applied settings. Later carriers deliver messages. Completion records delivery so a restart need not report the same answer twice. Stop a particular helper through the subagent control.

The [two-service review example](07-durable-internals.md) uses two parallel calls to the subagent namespace. `once` waits and archives the helper after its answer. `wait: true` waits and keeps it. Omitting both lets the script continue immediately and delivers the answer as a later message. JavaScript combines the promises in input order. Durable tracks nested calls and Roam tracks the conversations and delivery. Those stored facts are what survive loss of the script's VM.

Continue to [the internals walkthrough](07-durable-internals.md) or [the host and plugin guide](05-hosts.md).
