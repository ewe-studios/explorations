# System overview

Durable Streams on Cloudflare is an implementation of the external Durable Streams protocol: an append-only log service with resumable reads, realtime delivery, and publish-subscribe fan-out. One **Durable Object** orders each stream. A Durable Object is Cloudflare's named, single-location object with serialized access to its own SQLite storage. SQLite holds recent operations. R2 holds immutable history. Edge caching and WebSocket hibernation reduce repeated work and idle duration. Hibernation lets an idle object leave memory while its accepted WebSockets stay open.

## What the repository provides

The server package exposes the Durable Streams version one HyperText Transfer Protocol interface. Clients create streams, append bytes or JavaScript Object Notation messages, read from offsets, and close or delete streams. Readers can catch up, wait in a long poll, or receive Server-Sent Events. Producer identifiers make retries idempotent: a client-supplied producer identity lets the server recognise a repeated write and return its earlier result.

A second interface creates session streams called estuaries. An estuary is a durable destination stream that receives copies from source streams. Each estuary has a default 24-hour expiry after its last activity. An estuary subscribes to source streams. A source append is copied into every subscriber stream. Each subscriber still reads one ordinary durable stream with offsets and realtime delivery.

The workspace also contains these supporting packages.

| Package | Purpose |
|---|---|
| `server` | Worker, three Durable Object classes, storage, protocol, authentication, and fan-out |
| `estuary-client` | Generated TypeScript client for the server interface |
| `cli` | Setup and project creation commands |
| `proxy` | nginx origin configuration for a Cloudflare-proxied domain |
| `admin-core` | Stream and project administration application |
| `admin-subscription` | Session and fan-out administration application |
| `demo-draw` | Collaborative drawing example |
| `loadtest` | Load generator, metrics, worker, and cache diagnosis |
| `docs` | Slide presentation source |

The server package version is 0.8.0. The command-line package has the same version. The root release configuration keeps public packages aligned.

## The durable stream model

A stream is an ordered sequence stored under `/v1/stream/{projectId}/{streamId}`. A binary stream measures offsets in bytes. A JavaScript Object Notation stream measures offsets in messages. The wire offset also contains a segment sequence. This lets an offset remain meaningful after hot operations move to R2.

```ts
// packages/server/src/http/v1/streams/shared/offsets.ts:6-13
export function encodeOffset(offset: number, readSeq = 0): string {
  const safeOffset = Number.isFinite(offset) && offset > 0 ? Math.floor(offset) : 0;
  const safeReadSeq = Number.isFinite(readSeq) && readSeq > 0 ? Math.floor(readSeq) : 0;
  return `${String(safeReadSeq).padStart(OFFSET_WIDTH, "0")}_${String(safeOffset).padStart(
    OFFSET_WIDTH,
    "0",
  )}`;
}
```

The first part identifies the segment generation. The second part is relative to that segment. The client treats the token as opaque. It returns `Stream-Next-Offset` on the next request.

```mermaid
flowchart LR
    A[Create stream] --> B[Append operation]
    B --> C[SQLite hot log]
    C --> D[Read from offset]
    C --> E[Long-poll readers]
    C --> F[WebSocket readers]
    C --> G{Rotation threshold met?}
    G -->|Yes| H[Immutable R2 segment]
    G -->|No| C
    H --> D
```

A successful append returns the new tail. The append also notifies live readers, schedules a rotation check, records metrics, and starts fan-out when subscriptions exist. These later actions follow the ordered hot-log writes.

## The request boundary

The Worker owns cross-cutting request work. It parses paths, loads project configuration, applies Cross-Origin Resource Sharing rules, verifies tokens, authorizes operations, limits declared body size, and checks the edge cache. The Durable Object owns stream state.

```ts
// packages/server/src/http/router.ts:301-308
const streamHandler = async (c: any) => {
  const doKey = c.get("streamPath");
  const stub = c.env.STREAMS.getByName(doKey);
  const doneOrigin = createTimer(c, "edge.origin");
  const response = await stub.routeStreamRequest(doKey, c.req.raw);
  doneOrigin();
  return response;
};
```

Normal requests use `routeStreamRequest` as a remote procedure call. The internal WebSocket upgrade uses `fetch` because an upgrade response cannot cross the remote procedure call serializer. This distinction explains the two entry points on `StreamDO`.

```mermaid
sequenceDiagram
    participant C as Client
    participant W as Worker
    participant D as StreamDO
    participant Q as SQLite
    C->>W: Stream request
    W->>W: Path, security, body, and cache middleware
    W->>D: routeStreamRequest or WebSocket fetch
    D->>D: Internal Hono route
    D->>Q: Read or serialized write
    D-->>W: Protocol response
    W-->>C: Cache and security headers
```

Hono appears at both levels. The outer application handles public routes. The inner application handles stream methods. Domain functions such as `createStream`, `appendStream`, and `readStream` sit below the inner adapters.

## Why one object per stream matters

Cloudflare Durable Objects provide a single-threaded execution location for one object name. The implementation names the object `projectId/streamId`. Two writers to that name reach the same object. Mutations also run inside `blockConcurrencyWhile`.

```ts
// packages/server/src/http/v1/streams/append/http.ts:90-108
return ctx.state.blockConcurrencyWhile(async () => {
  try {
    const result = await appendStream(ctx, {
      streamId,
      payload: bodyBytes,
      contentType: parsed.value.contentType,
      streamSeq: parsed.value.streamSeq,
      producer: producer ?? undefined,
      closeStream,
    });

    return new Response(null, {
      status: result.status,
      headers: result.headers,
    });
  } catch (error) {
    return errorToResponse(error);
  }
});
```

The adapter catches errors inside the gate. A rejected gate callback can poison later input processing. The adapter converts the error into a protocol response inside the gate. Writes therefore remain serialized without turning an expected protocol error into an object-level failure.

**Aha:** The obvious append design would run validation, storage, and notifications as unrelated asynchronous tasks. This implementation orders operation and metadata writes before live delivery, rotation, metrics, and fan-out. A slow subscriber cannot move that ordering boundary. The storage helper runs statements sequentially without rollback, so callers must still handle partial write failures.

## Cost control is part of the architecture

The repository's main design choices map directly to Cloudflare resource dimensions.

| Mechanism | Resource avoided or reduced |
|---|---|
| `acceptWebSocket` | Durable Object wall-clock duration while idle |
| Socket attachments | Repeated database reads to reconstruct connection state |
| Edge cache | Worker and Durable Object requests for repeated reads |
| In-flight coalescing | Duplicate origin reads during concurrent misses |
| Long-poll pre-cache and stagger | Simultaneous origin bursts after an append |
| SQLite hot log | Object-storage writes on every append |
| R2 rotation | Hot-storage growth and repeated hot-history scanning |
| Fan-out batches | Unbounded concurrent destination writes |
| Queue threshold | Long inline fan-out for large subscriber sets |

These mechanisms do not make the service free. Connections still have establishment and message costs. Storage rows, R2 operations, registry reads, queue operations, and destination writes remain metered. [Cloudflare cost controls](10-cloudflare-cost-controls.md) gives formulas and current official prices.

The repository README quotes monthly dollar examples. Those examples are not benchmark output in the repository. This exploration derives its own examples from stated assumptions instead of repeating them as measured facts.

## Current boundaries

The implementation has several important cautions.

- `wrangler.toml` names `SubscriptionDO`, but source exports `StreamSubscribersDO`.
- Stream expiry is lazy and does not remove expired R2 objects.
- The Durable Object contains Server-Sent Events state and broadcast helpers, but its live route uses the WebSocket bridge.
- WebSocket sends do not inspect `bufferedAmount`.
- The root task list references package directories that are absent at this commit.
- Some OpenAPI route prose describes `Prefer: wait=N`, while the implemented long poll uses `live=long-poll`.

These are source observations, not claims that every deployment fails. [Critical assessment](15-critical-assessment.md) explains their effects and required verification.

## Related documents and next step

Read the [Repository map](01-repository-map.md) for complete package ownership. Read [System architecture](02-system-architecture.md) for component relationships. The [Protocol and offsets](03-protocol-and-offsets.md) document then defines the client-visible contract.

## Next document

Continue to the [Repository map](01-repository-map.md).
