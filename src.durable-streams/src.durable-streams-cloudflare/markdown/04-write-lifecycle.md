# Write lifecycle

Create, append, close, and delete share one serialization boundary per stream. The Durable Object runtime's `blockConcurrencyWhile` is the **object gate** in this document. It prevents another input from interleaving while the callback's asynchronous work is pending. Validation happens before the hot-log writes. Notifications and external cleanup happen afterward. Producer checks and idempotent create rules prevent common retries from writing duplicate data.

## Create a stream

`createStreamHttp` reads the request body and producer headers. It calls `createStream` inside `blockConcurrencyWhile`. `CreateStreamOptions` accepts the stream identifier, optional content type, payload, stream sequence, producer, close flag, privacy flag, expiry headers, and request address.

Creation follows this order.

1. Read `storage.sql.databaseSize` for this stream's Durable Object. `DO_STORAGE_QUOTA_BYTES` sets its limit, with a 10-gibibyte default. Reject writes at 90 percent.
2. Reject a payload larger than 8,388,608 bytes.
3. Reject simultaneous `Stream-TTL` and `Stream-Expires-At` headers.
4. Parse the selected expiry form.
5. Normalize an empty JavaScript Object Notation array on creation to an empty body. The new stream then has zero initial messages.
6. Load existing stream metadata.
7. Return an idempotent response or insert a new stream.
8. Evaluate producer state and append an optional initial body.
9. Schedule rotation and record metrics.
10. Return status 201 with `Location` and `Stream-Next-Offset`.

The default content type is `application/octet-stream`. The default expiry is no expiry. The default privacy flag is false.

The **registry** is Cloudflare Key-Value storage for project and stream metadata. After successful creation, edge middleware writes the stream's public flag there. A **reader key** is an optional secret associated with a private stream. Cache entries for such streams require the `rk` query component so a bare public address cannot expose their responses. [Security and configuration](11-security-and-configuration.md) explains the trust rules.

A **producer** is a writer identity with `Producer-Id`, `Producer-Epoch`, and `Producer-Seq`. Epoch identifies a writer generation. Sequence identifies its next write within that generation. Evaluation accepts the next sequence, rejects gaps and stale epochs, and recognizes repeated writes as duplicates. [Producers, expiry, and errors](08-producers-expiry-and-errors.md) gives the full state machine.

### Idempotent creation

An existing stream is not simply overwritten. Its content type, closed state, and expiry configuration must match the request. A mismatch returns 409 with a specific error code. A match returns status 200 and current stream headers.

Expiry matching is exact. If the existing row stores a relative time to live, the retry must supply the same `Stream-TTL`. If it stores an absolute expiry, the retry must supply the same `Stream-Expires-At`. An existing stream without expiry requires both values to be absent.

The idempotent path does not compare or append the request body. A same-configuration retry with different initial data returns 200 and ignores that new data.

```ts
// packages/server/src/http/v1/streams/create/index.ts:119-154
if (existing) {
  // IDEMPOTENT PATH: Stream already exists, validate it matches
  const contentType = contentTypeRaw ?? existing.content_type;

  // Content-type must match
  if (normalizeContentType(existing.content_type) !== normalizeContentType(contentType)) {
    throw new HttpError(409, ErrorCode.CONTENT_TYPE_MISMATCH, "content-type mismatch");
  }

  // Closed status must match
  if (closeStream !== (existing.closed === 1)) {
    throw new HttpError(
      409,
      ErrorCode.STREAM_CLOSED_STATUS_MISMATCH,
      "stream closed status mismatch",
    );
  }

  // TTL/expiry must match
  if (!ttlMatches(existing, ttlSeconds.value, effectiveExpiresAt)) {
    throw new HttpError(409, ErrorCode.STREAM_TTL_MISMATCH, "stream TTL/expiry mismatch");
  }

  // Return 200 with existing stream headers
  const nextOffsetHeader = await ctx.encodeTailOffset(streamId, existing);
  const headers = baseHeaders({
    "Content-Type": existing.content_type,
    [HEADER_STREAM_NEXT_OFFSET]: nextOffsetHeader,
  });
  applyExpiryHeaders(headers, existing);
  if (existing.closed === 1) {
    headers.set(HEADER_STREAM_CLOSED, "true");
  }

  return { status: 200, headers };
}
```

A creation with an initial body builds the same append batch used by `POST`. The initial metadata insert happens before that batch. A later batch error propagates as `BATCH_BUILD_FAILED` with the underlying response. The object gate prevents another writer from interleaving. It does not roll back the earlier metadata insert after a later failure.

```mermaid
flowchart TD
    A[PUT request] --> B[Quota, body, and expiry validation]
    B --> C{Stream exists?}
    C -->|Yes| D{Configuration matches?}
    D -->|No| E[409 conflict]
    D -->|Yes| F[200 with current tail]
    C -->|No| G[Insert stream metadata]
    G --> H{Initial body present?}
    H -->|Yes| I[Build and execute append batch]
    H -->|No| J[Schedule rotation check]
    I --> J
    J --> K[201 with Location and next offset]
```

## Append data

`appendStream` handles four broad cases: a closed stream, a duplicate producer, a close-only request, and a data append. It checks the quota and body limit before loading metadata. A missing stream returns 404.

A closed stream rejects new data with `STREAM_CLOSED`. Producer duplicates return 204 and the recorded offset. The close decision table combines stream state, body presence, and producer state.

| Current state | Request | Producer result | Response |
|---|---|---|---|
| Closed | Empty body with close flag | Absent, accepted, or duplicate | 204; a duplicate returns its recorded offset |
| Closed | Data with close flag | Duplicate | 204 with the recorded offset |
| Closed | Data with close flag | Absent or not a duplicate | 409 `STREAM_CLOSED` |
| Closed | Data without close flag | Any | 409 `STREAM_CLOSED` |
| Open | Empty body with close flag | Accepted or absent | 204 after closing |
| Open | Data with or without close flag | Accepted or absent | Normal append path |

For an open stream, these checks matter.

- The request content type must match stored metadata.
- Empty data without the close flag returns `EMPTY_BODY`.
- Data without a content type returns `CONTENT_TYPE_REQUIRED`.
- Producer evaluation runs before `Stream-Seq` regression validation.
- A close-only request updates closed metadata and broadcasts control messages.
- A data append builds operation rows, metadata changes, and an optional producer upsert.

`buildAppendBatch` returns deferred statement functions. `StreamDoStorage.batch()` awaits those functions sequentially. The object gate prevents concurrent mutation during that sequence.

This helper does **not** start a rollback transaction. Its name and source comment say batch, but each statement runs in order. A later failure does not restore earlier writes. Callers must handle partial batches rather than treating the helper as an all-or-nothing database transaction.

Before the storage excerpt below, the append path prepares edge-cache responses for current long-poll waiters. The excerpt starts at the subsequent ordered storage writes. [Reads, caching, and long polls](05-reads-caching-and-long-polls.md) shows that earlier preparation and the notification sequence together.

```ts
// packages/server/src/http/v1/streams/append/index.ts:411-448
// 7. Execute batch atomically
const doneBatch = ctx.timing?.start("append.batch");
await ctx.storage.batch(batch.statements);
doneBatch?.();

// 8. Notify long-poll waiters
ctx.longPoll.notify(batch.newTailOffset, LONGPOLL_STAGGER_MS);

// 9. Broadcast to live clients
const writeTimestamp = Date.now();
const doneBroadcast = ctx.timing?.start("do.broadcast");

await broadcastSse(
  ctx,
  streamId,
  meta,
  meta.content_type,
  batch.ssePayload,
  batch.newTailOffset,
  closeStream,
  writeTimestamp,
);

await broadcastWebSocket(
  ctx,
  streamId,
  meta,
  meta.content_type,
  batch.ssePayload,
  batch.newTailOffset,
  closeStream,
  writeTimestamp,
);

doneBroadcast?.();

// 10. Schedule segment rotation
ctx.state.waitUntil(ctx.rotateSegment(streamId, { force: closeStream }));
```

The method then records optional metrics and builds response headers. **Fan-out** means copying a source append into subscribed destination streams. It starts when a subscription binding and payload exist. This publish-subscribe feature is separate from the base stream protocol. [Estuary publish and subscribe](09-estuary-publish-subscribe.md) explains it.

An append without producer headers returns 204. An append with producer headers returns 200. Duplicate producer responses return 204. The recorded offset is carried in `Stream-Next-Offset`, not in a response body.

### Close semantics

A close-only request has an empty body and `Stream-Closed: true`. On an open stream, it calls `storage.closeStream`, updates optional producer state, wakes all long polls, and sends closed control messages. It does not build an operation row. Closing also forces a rotation check. **Rotation** moves older hot SQLite operations into immutable R2 object storage. [SQLite, R2, and rotation](07-sqlite-r2-and-rotation.md) explains that storage transfer.

A data append can carry the same close flag. Its batch writes the data and closed metadata together. Later data appends receive 409. A repeated close can be idempotent when it matches producer state.

`Stream-Seq` is an opaque, lexicographically ordered string supplied by the client. It adds optimistic stale-write detection separate from producer identity. When both the new value and `last_stream_seq` exist, a value less than or equal to the stored one returns `STREAM_SEQ_REGRESSION`. Clients choose a later string under their own ordering scheme. Producer duplicates bypass this regression check.

```mermaid
sequenceDiagram
    participant C as Client
    participant D as StreamDO
    participant Q as SQLite
    participant L as Live readers
    participant R as R2 and subscribers
    C->>D: POST payload and optional close
    D->>D: Validate metadata, producer, and sequence
    D->>Q: Execute operation and metadata batch
    D->>L: Notify long polls and WebSockets
    D->>R: Schedule rotation and fan-out
    D-->>C: Next offset and optional closed header
```

## Delete a stream

`handleDelete` runs inside the same object gate. It returns 404 when metadata is absent. Otherwise, it lists R2 segments before deleting SQLite records. This preserves the object keys needed for later cold cleanup. It then wakes long polls and closes live connections. WebSockets close with code 1000 and reason `stream deleted`.

External deletion continues through `waitUntil`, which lets background work finish after the response. Each R2 deletion has its own error handler. Registry deletion has at most three attempts. Backoff is 100 milliseconds after attempt one and 200 milliseconds after attempt two.

```ts
// packages/server/src/http/v1/streams/delete/index.ts:16-41
const segments = ctx.env.R2 ? await ctx.storage.listSegments(streamId) : [];

await ctx.storage.deleteStreamData(streamId);
ctx.longPoll.notifyAll();
await closeAllSseClients(ctx);
closeAllWebSockets(ctx);

// FIX-015: R2 segment deletion with per-segment error handling
if (ctx.env.R2 && segments.length > 0) {
  const r2 = ctx.env.R2;
  ctx.state.waitUntil(
    Promise.allSettled(
      segments.map(async (segment) => {
        try {
          await r2.delete(segment.r2_key);
        } catch (e) {
          logWarn(
            { streamId, r2Key: segment.r2_key, component: "r2-cleanup" },
            "R2 segment deletion failed",
            e,
          );
        }
      }),
    ),
  );
}
```

The response is 204 after local deletion and cleanup scheduling. A failed R2 or registry cleanup is logged. It does not change the already returned protocol success. Operators must therefore monitor cleanup logs and orphaned resources.

## Error and retry guide

| Condition | Status and code | Safe client action |
|---|---|---|
| Missing stream | 404 `STREAM_NOT_FOUND` | Create first or stop using the address |
| Body over eight mebibytes | 413 `PAYLOAD_TOO_LARGE` | Split the input |
| Hot storage at 90 percent quota | 507 `STORAGE_QUOTA_EXCEEDED` | Free storage or raise the configured limit |
| Different content type | 409 `CONTENT_TYPE_MISMATCH` | Use the original stream content type |
| Data append after close | 409 `STREAM_CLOSED` | Read the final tail or create another stream |
| Non-increasing `Stream-Seq` | 409 `STREAM_SEQ_REGRESSION` | Reload state and choose a later token |
| Repeated identical create | 200 | Reuse the existing stream |
| Repeated producer append | 204 | Use the returned recorded offset |

**Aha:** The create route treats an empty JavaScript Object Notation array as no initial body. The append route rejects that array. Creation can establish an empty JavaScript Object Notation stream without confusing an empty document with a message batch.

## Related documents and next step

Read [Protocol and offsets](03-protocol-and-offsets.md) for offset units and headers. [Producers, expiry, and errors](08-producers-expiry-and-errors.md) details retry rules. Continue to [Reads, caching, and long polls](05-reads-caching-and-long-polls.md) for the consumer side.

## Next document

Continue to [Reads, caching, and long polls](05-reads-caching-and-long-polls.md).
