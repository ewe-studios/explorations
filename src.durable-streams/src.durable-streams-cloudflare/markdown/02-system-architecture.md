# System architecture

The architecture has four runtime planes. The edge Worker handles trust and caching. `StreamDO` handles ordered stream state. Two subscription objects handle fan-out and expiry. External Cloudflare resources hold metadata, cold segments, queued work, and metrics.

## Component responsibilities

| Component | Owns | Does not own |
|---|---|---|
| Edge Worker | Path parsing, project configuration, token checks, Cross-Origin Resource Sharing, cache, and request coalescing | Stream ordering and hot-log mutations |
| `StreamDO` | Stream metadata, operations, producers, segments, long polls, WebSockets, reads, and rotation | Project signing keys and browser authentication |
| `StreamSubscribersDO` | Source-to-estuary identifiers, fan-out sequence, circuit state, and delivery mode | Source payload history and estuary read cursors |
| `EstuaryDO` | Estuary-to-source identifiers and expiry alarm | Client identity and source stream payloads |
| KV registry | Project signing secrets, Cross-Origin Resource Sharing settings, stream privacy, and reader keys | Ordered stream operations |
| R2 | Immutable length-prefixed segments | Hot append acknowledgement |
| Queue | Deferred fan-out batches for large topics or an open circuit | Exactly-once delivery |
| Analytics Engine | Optional operational datapoints | Protocol correctness |

The classes are exported through one Worker module.

```ts
// packages/server/src/http/worker.ts:12-26
export default class ServerWorker extends WorkerEntrypoint<BaseEnv> {
  // HTTP traffic delegates to existing factory
  async fetch(request: Request): Promise<Response> {
    return handler.fetch!(
      request as unknown as Request<unknown, IncomingRequestCfProperties>,
      this.env,
      this.ctx,
    );
  }

  // Queue handler for async fanout
  async queue(batch: MessageBatch): Promise<void> {
    return handler.queue!(batch, this.env, this.ctx);
  }
}
```

The module calls `createStreamWorker()` once at module scope. A `WorkerEntrypoint` instance exists per request. The shared handler preserves the in-flight coalescing map across requests in one isolate.

## Normal request flow

```mermaid
sequenceDiagram
    participant C as Client
    participant E as Edge Worker
    participant K as KV registry
    participant D as StreamDO
    participant S as SQLite
    C->>E: Version one request
    E->>E: Parse project and stream path
    E->>K: Read project and stream metadata
    E->>E: Apply authentication and authorization
    E->>E: Check cache and in-flight requests
    E->>D: routeStreamRequest
    D->>D: Build StreamContext
    D->>S: Execute domain operation
    D-->>E: Response with protocol headers
    E->>E: Cache, coalesce, and add response headers
    E-->>C: Final response
```

The middleware order matters. Path parsing runs before authentication because the project identifier selects signing keys. Authorization runs only on stream routes. Body-size and query checks run before cache processing. Server-Sent Events bypass the ordinary cache path because the edge must open an internal WebSocket.

```ts
// packages/server/src/http/router.ts:120-134
app.use("*", logger());

// #region docs-request-arrives
// Global middleware
app.use("*", pathParsingMiddleware);
app.use("*", corsMiddleware);
app.use("*", authenticationMiddleware);

// Stream-scoped middleware
app.use("/v1/stream/:streamPath{.+}", authorizationMiddleware);
app.use("/v1/stream/:streamPath{.+}", timingMiddleware());
app.use("/v1/stream/:streamPath{.+}", bodySizeLimit(MAX_APPEND_BYTES));
app.use("/v1/stream/:streamPath{.+}", rejectEmptyQueryParams(["offset", "cursor"]));
app.use("/v1/stream/:streamPath{.+}", createEdgeCacheMiddleware(inFlight));
// #endregion docs-request-arrives
```

Health, project configuration, estuary management, and stream routes share the outer application. The internal object application has a smaller task. It builds `StreamContext` and dispatches by method.

## Stream object construction and context

Each `StreamDO` constructs Drizzle-backed storage, a `ReadPath`, a long-poll queue, socket state, and a Hono application. Schema initialization runs inside `blockConcurrencyWhile`.

```ts
// packages/server/src/http/v1/streams/index.ts:40-48
constructor(ctx: DurableObjectState, env: StreamEnv) {
  super(ctx, env);
  this.storage = new StreamDoStorage(ctx.storage);
  this.readPath = new ReadPath(env, this.storage);
  this.app = this.createApp();
  ctx.blockConcurrencyWhile(async () => {
    this.storage.initSchema();
  });
}
```

`StreamContext` exposes storage plus higher-level object operations. Domain functions receive this one context. They can resolve offsets, read either storage tier, notify waiters, broadcast, and schedule rotation without knowing the outer Worker.

```mermaid
flowchart TD
    R[Internal request] --> C[StreamContext middleware]
    C --> M{Method}
    M -->|PUT| P[createStreamHttp]
    M -->|POST| A[appendStreamHttp]
    M -->|GET or HEAD| G[readStreamHttp or headStreamHttp]
    M -->|DELETE| D[handleDelete]
    P --> V[Domain function and storage]
    A --> V
    G --> V
    D --> V
```

The raw `fetch` method only admits `live=ws-internal`. All other calls use `routeStreamRequest`. This is a transport constraint, not two versions of the protocol. Both paths reach the same internal routes and domain functions.

## Read architecture

`ReadPath` sits between the read domain and storage. It caches recent results for 100 milliseconds. It also shares in-flight reads. Its key includes stream, tail, closed state, requested offset, and chunk limit. A tail change therefore creates a new key.

A read selects one tier. An offset at or after `segment_start` uses SQLite. An earlier offset selects a covering R2 segment. The response does not combine tiers. The returned offset tells the client where to continue. A later request can cross into the next segment or hot storage.

This design targets responses at `MAX_CHUNK_BYTES`, which is 262,144 bytes. One large first operation can exceed that target. The design also makes cache keys immutable for historical responses. [Reads, caching, and long polls](05-reads-caching-and-long-polls.md) gives the full read path.

## Realtime architecture

Long polls stay in the object for at most four seconds. A writer pre-fills edge-cache entries for ready waiter URLs. It wakes one waiter immediately and spreads other wakeups across 100 milliseconds. The first response can populate the shared cache before the remaining requests arrive.

Server-Sent Events use a different path. The edge opens an internal WebSocket with `stub.fetch`. `StreamDO` accepts it with the hibernation interface. Catch-up reads send data and control frames until the tail. Appends broadcast later frames. The edge translates each frame into Server-Sent Events.

```mermaid
flowchart LR
    subgraph Edge
        C[Client Server-Sent Events] <--> B[WebSocket bridge]
        L[Long-poll cache]
    end
    subgraph Object[StreamDO]
        W[WebSocket accepted for hibernation]
        Q[LongPollQueue]
        A[Append commit]
    end
    B <--> W
    L <--> Q
    A --> W
    A --> Q
```

The object also has direct Server-Sent Events client helpers. No current route populates that client map. The deployed live route is the WebSocket bridge. The document does not treat unused direct Server-Sent Events state as a second active transport.

## Fan-out architecture

A source append schedules `fanoutOnly` with `waitUntil`. The source object uses one `StreamSubscribersDO` per source stream. That object persists a sequence for producer deduplication. It selects inline delivery or queue delivery.

Inline delivery uses groups of 50 destination writes. Each write has a 10-second timeout. Large subscriber sets use the queue when the count exceeds 200 and a queue binding exists. Queue messages also contain at most 50 estuary identifiers. The consumer calls the same `fanoutToSubscribers` function.

`EstuaryDO` stores reverse links and an alarm. The default expiry is 86,400 seconds. Its alarm removes forward links, deletes the estuary stream, and clears its own tables.

**Aha:** Fan-out reuses the durable stream as the subscriber queue. It does not introduce a separate message history or cursor store. A source has forward subscriber identifiers. An estuary has reverse source identifiers. Each estuary remains an ordinary stream with its own offsets and retention.

## Failure and consistency boundaries

A source append completes its ordered writes before fan-out starts. There is no transaction across source and destination objects. The intended destination producer deduplication is inactive because production sends `X-Producer-*` while the parser expects `Producer-*`. Queue failures retry. Inline failures update a circuit breaker. After five consecutive failures, the circuit opens. It permits another attempt after 60 seconds.

This is at-least-once delivery with possible duplicate destination appends at this commit. It is not an atomic multi-object transaction. A process failure between source writes and `waitUntil` completion can still require operational investigation. Metrics do not cover every inline and queued path.

## Related documents and next step

The [Repository map](01-repository-map.md) gives file ownership. [Protocol and offsets](03-protocol-and-offsets.md) defines the public operations. [Estuary publish and subscribe](09-estuary-publish-subscribe.md) traces fan-out in detail.

## Next document

Continue to [Protocol and offsets](03-protocol-and-offsets.md).
