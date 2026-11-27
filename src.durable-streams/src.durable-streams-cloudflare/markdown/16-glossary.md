# Glossary

This glossary defines the protocol, storage, realtime, subscription, and Cloudflare terms used in the exploration. Definitions reflect the implementation at the explored commit. Cross-links lead to the documents that show each mechanism.

## Protocol terms

**Durable stream.** An ordered sequence of bytes or JavaScript Object Notation messages at a version one address. A reader resumes from an offset instead of relying on a live connection for every event.

**Offset.** An opaque continuation token with `read_seq` and a relative position. Binary positions count bytes. JavaScript Object Notation positions count messages. See [Protocol and offsets](03-protocol-and-offsets.md).

**Tail.** The position immediately after the latest accepted operation. `Stream-Up-To-Date: true` means a response reached the current tail.

**Producer.** A writer identified by `Producer-Id`, `Producer-Epoch`, and `Producer-Seq`. Producer state suppresses repeated writes and rejects stale generations.

**Epoch.** A producer generation. A new epoch starts at sequence zero. A lower epoch is stale. State expires after seven days of inactivity.

**`Stream-Seq`.** A separate optimistic concurrency token. It must increase lexicographically. It is not the producer sequence.

**Idempotent create.** A repeated `PUT` that succeeds only when content type, closed state, and expiry configuration match the existing stream.

**Closed stream.** A terminal stream that rejects later data appends. A close-only request can still be idempotent.

**Entity tag.** A validator built from stream identifier, start offset, end offset, and closed state. `If-None-Match` can produce a 304 response.

## Storage terms

**`StreamDO`.** The Durable Object that owns one stream's metadata, hot operations, producer state, segment index, long polls, and WebSockets.

```ts
// packages/server/src/http/v1/streams/index.ts:32-38
export class StreamDO extends DurableObject<StreamEnv> {
  private storage: StreamDoStorage;
  private longPoll = new LongPollQueue();
  private sseState: SseState = { clients: new Map(), nextId: 0 };
  private readPath: ReadPath;
  private rotating = false;
  private app: Hono<DoAppEnv>;
```

**Hot log.** Recent rows in the object's SQLite `ops` table. Appends commit there before any R2 rotation.

**Cold segment.** An immutable R2 object containing four-byte length-prefixed messages. A SQLite `segments` row records its key and absolute range.

**`read_seq`.** The segment generation in an offset token and segment metadata. Rotation increments it.

**`segment_start`.** The absolute position where the current hot segment begins. Earlier positions require historical segment lookup.

**Rotation.** The process that verifies a gapless hot range, uploads a cold segment, advances metadata, and usually deletes rotated hot rows.

```mermaid
flowchart LR
    O[ops hot rows] --> R[Rotation]
    M[stream_meta] --> R
    R --> C[R2 cold segment]
    R --> S[segments index row]
    R --> U[Increment read_seq and segment_start]
```

**`blockConcurrencyWhile`.** The Durable Object input gate used to serialize schema initialization and mutations. Adapters catch expected errors inside the callback to avoid poisoning the gate.

## Realtime terms

**Long poll.** A read that waits up to four seconds when no data is available. Data returns status 200. Timeout returns 204 with `Cache-Control: no-store`.

**Pre-cache.** A write-time read that stores responses for ready waiter addresses before those waiters wake.

**Scout.** The first long-poll waiter resolved immediately. Other waiters receive random delays within the 100-millisecond stagger window.

**Server-Sent Events.** A browser-compatible stream of `event: data` and `event: control` frames. The edge produces these frames from an internal WebSocket.

**WebSocket hibernation.** A Cloudflare capability that lets an idle object leave memory while accepted sockets remain connected. `acceptWebSocket` enables it. `accept()` does not provide the same idle behavior.

**Attachment.** Small structured state serialized on a WebSocket. The implementation stores offset, content type, base64 flag, cursor, and stream identifier.

```ts
// packages/server/src/http/v1/streams/realtime/handlers.ts:628-637
const attachment: WsAttachment = {
  offset,
  contentType,
  useBase64,
  cursor,
  streamId,
};

ctx.state.acceptWebSocket(server, [streamId]);
server.serializeAttachment(attachment);
```

**Cursor.** A decimal count of 20-second intervals since 2024-10-09 at midnight Coordinated Universal Time. The live read address carries it as a query parameter, so a new cursor creates a new cache key. It is not the durable resume offset.

**Coalescing.** Combining concurrent identical reads or misses into one upstream operation. The Worker does this for edge cache misses; `ReadPath` does it inside one object.

**Backpressure.** Control of outbound work when a reader is slow. Current WebSocket broadcasts do not inspect `bufferedAmount`, so application-level backpressure is absent.

## Subscription terms

**Estuary.** A derived stream that receives copies of events from one or more source streams. Older code calls it a session. Its content is an ordinary `StreamDO`; a separate `EstuaryDO` stores reverse links and an expiry alarm.

**Session.** The older name for an estuary. `SessionDO` is the older name for `EstuaryDO`.

**Forward link.** A source stream's `StreamSubscribersDO` record naming an estuary. **Reverse link.** An `EstuaryDO` record naming a source stream.

**Fan-out sequence.** A per-source counter persisted with the subscriber object. It is intended to supply `Producer-Seq` for destination writes.

**`StreamSubscribersDO`.** The source-keyed object that stores estuary identifiers, fan-out sequence, and in-memory circuit state.

**`EstuaryDO`.** The estuary-keyed object that stores source identifiers and an expiry alarm.

**Fan-out.** Copying one source payload into every subscribed estuary through ordinary destination appends.

**Inline fan-out.** Destination calls made in sequential batches of 50 concurrent requests. Each request has a 10-second timeout.

**Queue fan-out.** Deferred delivery with at most 50 estuary identifiers per queue message. It requires `FANOUT_QUEUE` and either more than 200 subscribers or an open circuit.

**Circuit breaker.** In-memory failure control that opens after five consecutive failure outcomes and waits 60 seconds before another inline attempt.

**At-least-once delivery.** A goal in which retries can repeat delivery. The design intends producer deduplication to hide repeats. The current `X-Producer-*` mismatch prevents that protection in production fan-out.

```mermaid
flowchart TD
    S[Source stream] --> F[StreamSubscribersDO]
    F -->|Inline or queue| E1[Estuary stream A]
    F -->|Inline or queue| E2[Estuary stream B]
    R[EstuaryDO] --> A[Expiry alarm]
    A --> F
    A --> E1
```

## Platform and operations terms

**Worker.** The public edge compute entry point. It handles routing, authentication, authorization, caching, and the Server-Sent Events bridge.

**Durable Object.** A named Cloudflare stateful object. One object serializes work for its name. Duration billing applies per active object, not per connection.

**KV registry.** Metadata storage for project signing secrets, Cross-Origin Resource Sharing settings, stream privacy, content type, and reader keys.

**R2.** Object storage used for immutable stream segments. It is not in the initial append acknowledgement path.

**Analytics Engine.** Optional metrics destination for stream, subscription, and close events. Some fan-out paths do not emit all defined metrics.

**Queue.** Deferred fan-out transport with retries and a dead-letter queue for messages that fail all retries. It does not reduce the total destination writes.

**Alarm.** A Durable Object scheduled callback stored with the object. Subscription delivery, lease expiry, and estuary cleanup use alarms.

**Remote procedure call.** A direct method call on a Durable Object stub. Normal stream requests use `routeStreamRequest`. WebSocket upgrades use `fetch` because upgrade responses cannot use the remote procedure call serializer.

**`waitUntil`.** A lifetime extension for work after a response. Rotation, fan-out, R2 cleanup, registry cleanup, and cache writes use it. Pending work can still retain resources.

**CDN.** The external Cloudflare cache layer that can sit before the nginx origin. A hit there can avoid the Worker. A `caches.default` hit inside middleware still occurs after the Worker starts.

**Reader key.** An unguessable address component for private-stream cache entries. It does not replace token authorization in current middleware.

**Grandfather review.** A source-fidelity review of names, numbers, flows, and coverage. The [Critical assessment](15-critical-assessment.md) records mismatches found through that approach.

## Source constants as quick reference

```ts
// packages/server/src/http/shared/limits.ts:15-21
export const LONGPOLL_STAGGER_MS = 100;
export const SEGMENT_MAX_BYTES_DEFAULT = 4 * 1024 * 1024;
export const SEGMENT_MAX_MESSAGES_DEFAULT = 1000;
export const MAX_SSE_CLIENTS_DEFAULT = 10_000;
export const SSE_BROADCAST_BATCH_SIZE = 100;
/** Default DO storage quota (10 GB). Writes are rejected at 90% of this value. */
export const DO_STORAGE_QUOTA_BYTES_DEFAULT = 10 * 1024 * 1024 * 1024;
```

The client-maximum constant is declared but not enforced by the current bridge. `SSE_BROADCAST_BATCH_SIZE` is used for batched sends. `SSE_RECONNECT_MS`, declared earlier in the same file, is not used by current server code. Read declarations together with call sites before treating a constant as behavior.

**Aha:** Most terms separate position from transport. The offset is durable protocol state. The cursor is a cache aid. The attachment is connection state. The fan-out sequence is a write identifier. None of these values is a subscriber read cursor.

## Related documents and completion

Return to the [Overview](00-overview.md) for the system summary or the [Reading index](README.md) for the full document map. [Critical assessment](15-critical-assessment.md) lists current defects. [Cloudflare cost controls](10-cloudflare-cost-controls.md) defines the billing terms in detail.

## Next document

This is the final document. Return to the [Reading index](README.md).
