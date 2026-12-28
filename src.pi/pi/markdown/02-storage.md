# Pi Durable and the boundary of a commit

A transcript can tell you an assistant requested a build. To recover after a crash you also need to know whether the build started, which task owns it, and what should wake that task. `packages/durable` stores these facts together. Start at `src/harness/harness.ts`, then follow `src/session/transaction.ts`, `session.ts` and `writer.ts`.

## Three kinds of record

| Record | Example | Read it to answer |
| --- | --- | --- |
| Immutable entry | `pi.user`, `pi.assistant`, `pi.tool-result`, `pi.system`, `pi.reset` | What happened and in what transcript order? |
| Mutable document | `pi.agent`, `pi.provider`, `pi.inbox`, `pi.live`, `pi.usage` | What is selected, queued, running or spent now? |
| Task | `pi.generation`, `pi.tool` or an extension task | Which phase and checkpoint can run next, and who owns it? |

`Harness.open` binds a storage instance to models, a registry and a Chord context. `root` creates the root conversation on first use. Compare handles by ID. A host can create other conversations in the same storage. `conversation.commit` gives a transaction that can append an entry, change a document and create work atomically. `admit(tx, draft)` can place an input inside that transaction. Its result stays provisional until the enclosing commit succeeds.

For example, an application can mark a ticket “submitted” in its own Durable document and admit the ticket's question together. A crash cannot persist only half that transaction. An HTTP call to an external ticket tracker is outside that guarantee. Record an intent and use an idempotency key when making that call.

## How the writer publishes

```mermaid
sequenceDiagram
    participant C as Conversation
    participant S as Session
    participant W as Writer
    participant B as Storage
    participant V as Watcher
    C->>S: Commit entries, documents and task
    S->>W: Admit logical commit with affected keys
    W->>B: Commit ordered batches
    B-->>W: Receipt for each stored sequence
    W->>S: Publish in admission order
    S-->>V: New view and operations
    S-->>C: Resolve commit
```

The Session orders mutations. The writer can group independent work into fewer storage round trips. A read that needs a key still awaiting publication must wait. Each stored logical batch retains its own sequence number. A receipt says storage accepted the batch. Publication then adopts it in memory and updates observers in order.

Imagine A, B and C travelling together. If the backend's consistency checks refuse B, it can report A stored and stop before C. If the connection breaks during commit, the caller may have **no reliable outcome**. A storage failure ends this Harness, pending waits reject with `SessionFailed` and `onReport` receives `storage_failed`. Reopen and reconcile by request ID. Blindly repeating the external effects of A would be unsafe.

## What a live view promises

Ordinary stored commits publish after storage. **Deferred progress is an exception.** Streaming partial answers and tool output normally update at most every 100 ms. A watcher can see a change to `pi.live` before it reaches storage. A commit touching that document, eviction from memory, close or the configured persistence interval flushes accumulated changes. A hard crash can erase the newest visible fragment. Keep irreversible decisions in ordinary commits.

A slow observer can receive several changes folded into one delivery. Above 10,000 pending operations it can receive a replacement view. Render the resulting state and page back through entries when necessary. Counting callbacks does not count tokens, commits or turns. Compare `src/harness/view.ts` with `test/harness-deferred-progress.test.ts`.

## Choosing the backend

| Adapter | Where it fits | Operational consequence |
| --- | --- | --- |
| `MemoryStorage` | Tests and ephemeral demos | Nothing survives process exit |
| `openNodeSqliteStorage` | Local persistent agent | WAL with NORMAL synchronization tolerates process crashes, recent writes can be lost on power failure |
| `openNodeJsonlStorage` | Inspectable append-only history | Writable open repairs torn records, optionally fsync, history held in memory |
| `IndexedDbStorage` | Browser | Coordinate writer ownership across tabs and consider eviction |
| `openDurableObjectSqliteStorage` | SQLite-backed Cloudflare Durable Object | The host must arrange alarms and use a common queue for shared database operations |
| `StoreStorage.open` | Chord worker such as Roam | Named owner, common store commit queue, ID allocation and export |

Arrange one writer per storage. Harness read-only mode disables recovery and scheduling. A JSONL viewer must also open the **adapter** read-only because a normal open can repair the directory before Harness options apply. The Durable JSONL directory and CLI session file have distinct formats.

In `src/storage/store/`, read `tables.ts` for definitions, `commit.ts` for changes, `queries.ts` for reads, and `migrations.ts` for evolution. Sharing the queue with Chord gives a common order. Two separate commits still have separate outcomes. [Example 35](https://github.com/earendil-works/pi/blob/d5c6ac060b2949b62a0ff274da7e27fb10ed0cbb/packages/durable/test/examples/35-durable-on-the-store.ts) places a Chord object's records beside Durable records and exports both.

## Changing the model's memory

A fork continues independently through a chosen entry, inherits the agent at that point and gets a new `pi.provider` identity. An existing conversation keeps that identity through restarts, compaction, resets and model changes. A reset changes the context boundary while retaining history. A handoff can reset context with a message and continue the same run. Compaction summarizes older context and preserves the recent portion. Inspect `src/harness/context.ts`, `compaction.ts` and `src/session/forks.ts` before treating a shorter model request as evidence of data loss.

Next, [follow a run through recovery](03-recovery.md).
