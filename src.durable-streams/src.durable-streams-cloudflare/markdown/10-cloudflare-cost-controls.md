# Cloudflare cost controls

The implementation controls cost by reducing active Durable Object time, duplicate reads, hot storage, and fan-out concurrency. It does not eliminate request, row, storage, or destination-write charges. Continuous idle long polling and large fan-out sets can still create large bills.

## 1. Billing dimensions that matter

Cloudflare Workers and Durable Objects have different billing models. A design that is cheap for one can be expensive for the other. The tables below use official Cloudflare pages accessed on 2026-11-24. They are not repository benchmarks.

**Hibernation** means Cloudflare can remove an idle object from memory while preserving its hibernation-capable WebSocket connections. Qualifying idle time stops generating object duration. Later messages or requests can wake the object.

### Workers Standard

| Dimension | Included per month | Overage |
|---|---:|---:|
| Requests | 10 million | $0.30 per additional million |
| Central processing unit time | 30 million milliseconds | $0.02 per additional million milliseconds |
| Duration | No charge or limit on the Standard plan | Not applicable |

The Workers plan has a $5 monthly account minimum. Subrequests from a Worker are not billed as separate Worker requests. Durable Object calls have their own request billing.

### Durable Objects

| Dimension | Included per month on the paid plan | Overage |
|---|---:|---:|
| Requests | 1 million | $0.15 per million |
| Duration | 400,000 gigabyte-seconds | $12.50 per million gigabyte-seconds |
| SQLite rows read | 25 billion | $0.001 per million rows |
| SQLite rows written | 50 million | $1.00 per million rows |
| SQLite stored data | 5 gigabyte-months | $0.20 per gigabyte-month |

Duration uses a fixed billing assumption of 128 megabytes, or 0.128 gigabytes, per active object. This is not an application memory setting. Wall-clock time counts while an object executes or remains in memory without qualifying for hibernation. Concurrent requests on one object share duration.

Each remote procedure call method on a Durable Object stub starts a billed session. A session is one method invocation. It is counted separately from the outer Worker request. Twenty incoming WebSocket messages count as one billed request. Outgoing messages and protocol pings are free. WebSocket establishment is a billed request. Alarm invocations are also billed requests. Every `setAlarm()` is one SQLite row written.

Pending input and output are unfinished requests, network calls, or writes whose promises have not settled. They can retain an object for up to 15 minutes per operation. Calling `accept()` on a WebSocket generates duration for the whole connection. `acceptWebSocket()` permits idle hibernation after handlers finish.

### R2 Standard storage

R2 is Cloudflare's object storage service. The implementation uses it for immutable historical stream segments.

| Dimension | Monthly free allowance | Standard price |
|---|---:|---:|
| Stored data | 10 gigabyte-months | $0.015 per gigabyte-month |
| Class A operations | 1 million | $4.50 per million |
| Class B operations | 10 million | $0.36 per million |
| Internet egress | Free | Free |

The **Key-Value registry** stores project and stream settings. Registry operations are reads and writes of that metadata. Queues and Analytics Engine have separate usage dimensions. The nginx host and any separately operated public network entry service also have costs. The cited pages do not cover those resources, so this document does not assign them prices.

## 2. The cost-control map

**Origin** means the Worker and Durable Object service behind a cache or content delivery network. An origin read reaches that service instead of finishing at an earlier cache.

A socket **attachment** is small per-connection state stored by `serializeAttachment`. Cloudflare preserves it across hibernation. The object can recover its read position without reconstructing that state from the database.

| Code mechanism | Avoided work | Remaining charge | Details |
|---|---|---|---|
| `acceptWebSocket` and attachments | Idle object duration and connection-state reconstruction | Establishment requests, active append work, and close events | Section 3 |
| Worker edge cache | Repeated Durable Object reads | The Worker request has already started | Section 5 |
| Content Delivery Network before an origin proxy | Worker and Durable Object requests on a cache hit | Proxy host and network configuration | Section 5 |
| Object read coalescing | Duplicate SQLite or R2 reads during bursts | One shared read and Worker processing | Section 5 |
| Long-poll pre-cache | Origin reads after waiter wakeups | One read per unique waiter address and cache writes | Section 4 |
| SQLite hot log | An R2 write for every append | SQLite row writes, reads, and stored data | Section 6 |
| R2 segment rotation | Hot database growth and repeated hot-history reads | R2 uploads, segment reads, and operation deletes | Section 7 |
| Inline fan-out batches | Unbounded concurrent destination calls | One destination append per subscriber | Section 8 |
| Queue fan-out | Long inline wait and burst concentration | Queue operations plus the same destination appends | Section 8 |
| Circuit breaker | Repeated calls during destination failure | Skipped delivery when no queue exists | Section 8 |

```ts
// packages/server/src/http/v1/streams/realtime/handlers.ts:636-637
ctx.state.acceptWebSocket(server, [streamId]);
server.serializeAttachment(attachment);
```

The hibernation interface is the main idle-connection lever. It must be evaluated together with object cardinality. Cloudflare bills duration per active object, not per socket.

## 3. Idle duration: the decisive calculation

Use a 30-day month.

```text
Seconds = 30 × 24 × 60 × 60 = 2,592,000
Duration per continuously active object = 2,592,000 × 0.128
                                        = 331,776 gigabyte-seconds
Monthly overage = max(0, total duration - 400,000)
                  ÷ 1,000,000 × $12.50
```

Assume every object remains active all month without qualifying for hibernation.

| Scenario | Monthly duration | Duration overage |
|---|---:|---:|
| One active object with 10,000 sockets | 331,776 gigabyte-seconds | $0 within included duration |
| 100 active objects | 33,177,600 gigabyte-seconds | $409.72 |
| 1,000 active objects | 331,776,000 gigabyte-seconds | $4,142.20 |
| 10,000 active objects | 3,317,760,000 gigabyte-seconds | $41,467.00 |

These examples exclude requests, rows, storage, central processing unit time, and other services. They show why a statement such as “1,000 connections cost a fixed amount” is incomplete. One stream object with 1,000 connections differs from 1,000 stream objects with one active connection each.

The implementation creates one `StreamDO` per `projectId/streamId`. Many readers of a hot stream share one object's duration. Many simultaneously active streams multiply duration. Hibernation removes qualifying idle duration in both cases.

```mermaid
flowchart TD
    subgraph Shared[One hot stream]
        C1[Many readers] --> D1[One StreamDO]
        D1 --> H1[One active-object duration while awake]
    end
    subgraph Many[Many active streams]
        C2[Readers distributed by stream] --> D2[Many StreamDO instances]
        D2 --> H2[Duration multiplies by active object count]
    end
    H1 --> S[Idle hibernation stops qualifying duration]
    H2 --> S
```

### Why Server-Sent Events can hibernate

**Catch-up** means sending events between a new reader's saved offset and the current stream tail. A broadcast sends later appends to established readers.

The browser uses Server-Sent Events to the edge Worker. The Worker uses a separate internal WebSocket to the object. The object accepts that socket with `acceptWebSocket`. After catch-up or broadcast handlers finish, the object can become idle. Cloudflare preserves sockets and attachments. Later appends wake the object and retrieve tagged sockets.

```mermaid
flowchart LR
    B[Browser] -->|Server-Sent Events connection| W[Edge Worker]
    W -->|Internal hibernation-capable WebSocket| D[StreamDO]
    D -->|Handlers finish and no work is pending| H[Object hibernates]
    A[Later append] --> D
    D -->|Socket attachment restores position| W
    W -->|Server-Sent Events frame| B
```

Qualifying for idle hibernation requires three conditions:

1. WebSockets use the hibernation interface rather than `accept()`.
2. Event handlers have finished.
3. No pending input, output, alarm, or callback requires the object to remain active.

Workers Standard does not charge for connection duration. It charges requests and central processing unit time. Holding an idle Server-Sent Events response at the edge therefore avoids the Durable Object wall-clock charge described above.

Alarms, incoming requests, and scheduled callbacks can prevent hibernation. Constructor work runs again after eviction. `StreamDO` constructs storage and routing objects. It initializes schema inside `blockConcurrencyWhile`, which blocks other input until initialization finishes. Operators should measure this wake-up work on hot and cold objects.

## 4. Long polling can reverse the savings

A long poll waits for at most four seconds. It uses a timer while waiting. A continuous client reconnects after every timeout or data response. Timeout responses have `Cache-Control: no-store`, so they cannot reuse an edge-cached empty result.

The following excerpt proves the timeout's `no-store` rule. The offset, closed-state, and cursor fields preserve protocol state. They do not change the request-count calculation.

```ts
// packages/server/src/http/v1/streams/realtime/handlers.ts:369-379
if (timedOut) {
  const headers = buildLongPollHeaders({
    meta: current,
    nextOffsetHeader: await ctx.encodeTailOffset(streamId, current),
    upToDate: true,
    closedAtTail: current.closed === 1 && current.tail_offset === offset,
    cursor: generateResponseCursor(url.searchParams.get("cursor")),
  });
  headers.set("Cache-Control", "no-store");
  return new Response(null, { status: 204, headers });
}
```

Consider 10,000 clients polling an idle stream continuously for 30 days.

```text
Polls per reader = 2,592,000 ÷ 4 = 648,000
Total polls = 648,000 × 10,000 = 6,480,000,000
Worker request overage ≈ (6,480 - 10) × $0.30 = $1,941.00
Durable Object request overage ≈ (6,480 - 1) × $0.15 = $971.85
Combined request overage ≈ $2,912.85
```

The calculation assumes every poll reaches the Worker and object once. It excludes central processing unit time, KV reads, rows, and active-object duration. It also assumes no platform caching or client throttling changes the request count. The actual deployment topology can change the Worker portion, but not the need to control poll frequency.

Long-poll pre-caching helps when data exists. A **waiter address** is the complete read address for one pending offset and cursor. The writer reads each distinct ready address and stores a cacheable response before waking clients.

The first awakened reader is the **scout**. Its response can populate the edge cache before other readers reconnect. The remaining ready readers receive random delays inside a 100-millisecond window. This spreads their arrival times. Pre-caching and staggering reduce append-driven origin bursts. They do not make idle timeout loops free. [Reads, caching, and long polls](05-reads-caching-and-long-polls.md) gives the complete mechanism.

```mermaid
sequenceDiagram
    participant C as Idle long-poll client
    participant W as Worker
    participant D as StreamDO
    loop Every four seconds per client
        C->>W: Poll at tail
        W->>D: No cached timeout response
        D->>D: Wait on timer
        D-->>C: 204 no-store
    end
    Note over C,D: Request and active-object costs repeat
```

For many idle readers, Server-Sent Events usually align better with the billing model. Long polling is useful for restricted networks and simple clients. It needs client backoff, connection limits, and request monitoring at scale.

## 5. Cache hits have two different meanings

The code calls `caches.default` inside Worker middleware. Authentication, authorization, and path parsing run before that lookup. A hit avoids the Durable Object request and storage read. It does not undo the already started Worker request.

`waitUntil` extends the Worker's lifetime so background work can finish after the response. It does not make that work free. Pending work can also affect object retention.

```ts
// packages/server/src/http/middleware/cache.ts:71-81
const cc = wrapped.headers.get("Cache-Control") ?? "";
const atTail = wrapped.headers.get(HEADER_STREAM_UP_TO_DATE) === "true";
// Don't cache responses at bare URLs for streams with a reader key.
// Without this guard, an authenticated client without ?rk would populate
// a cache entry at a guessable URL that anyone could then hit.
const hasReaderKey = streamMeta?.readerKey;
const urlHasRk = url.searchParams.has("rk");
if (!cc.includes("no-store") && (!atTail || isLongPoll) && !(hasReaderKey && !urlHasRk)) {
  waitUntil(caches.default.put(cacheUrl, wrapped.clone()));
  return true;
}
```

The repository also has a standalone nginx deployment path. A Content Delivery Network can sit in front of that proxy. A hit there can avoid invoking the origin Worker at all. This is a different saving. The proxy itself has a host cost and must be included in a deployment budget.

Cache exclusions protect correctness and privacy. Plain at-tail reads are not cached. Private streams require a reader-key component in the cache address. These exclusions can increase origin work, but removing them would serve stale or unauthorized data.

Object-level `ReadPath` coalescing is another layer. Identical concurrent misses share one storage-read promise. Recent results remain reusable for 100 milliseconds. Up to 1,000 in-flight reads can be shared. This reduces storage work during bursts. It does not reduce the number of public requests.

## 6. Append and SQLite row cost

A **producer** is a writer identity used for retry deduplication. It combines an identifier, epoch, and sequence. Without that identity, the append path skips producer-state work.

The `ops` table holds operation payloads. The `stream_meta` table holds current stream state. A binary append without a producer writes one operation row and updates one metadata row. A producer adds an upsert. A JavaScript Object Notation array writes one operation row per value, plus metadata and optional producer state.

```text
Binary rows written per append ≈ 2 without producer, 3 with producer
JSON rows written per append ≈ message count + 1 without producer
JSON with producer ≈ message count + 2
```

Rotation adds a segment row, metadata update, and deleted operation rows. Cloudflare counts deletes as rows written. `setAlarm()` also counts as one row written. Read paths consume row reads for metadata, producer checks, operations, and segment lookup.

For example, 100 million simple binary appends without producers produce approximately 200 million row writes before rotation.

```text
Overage rows = 200 million - 50 million included = 150 million
Row-write overage = 150 × $1.00 = $150
```

This is only one dimension. The same appends also create Worker requests, Durable Object requests, active duration, stored data, metrics, possible fan-out, and rotation work. A JavaScript Object Notation batch of 100 values creates about 101 row writes without a producer. Grouping values into one request reduces request count more than it reduces row writes.

`rotateSegment` runs after every create and append through `waitUntil`. It loads metadata before deciding whether thresholds are met. The threshold check avoids an R2 upload, but the scheduling and metadata read still exist.

```ts
// packages/server/src/http/v1/streams/shared/rotate.ts:33-40
if (!env.R2) return { rotated: false };

const meta = await storage.getStream(streamId);
if (!meta) return { rotated: false };

const shouldRotate =
  force || meta.segment_messages >= segmentMaxMessages || meta.segment_bytes >= segmentMaxBytes;
if (!shouldRotate) return { rotated: false };
```

Create and append check `ctx.state.storage.sql.databaseSize` before writing. `DO_STORAGE_QUOTA_BYTES` configures the per-object limit. Its default is 10 gibibytes. The guard returns `STORAGE_QUOTA_EXCEEDED` at 90 percent of that limit. This limits one object's storage growth. It does not delete data or prevent an account-level bill. Rotation and explicit deletion perform that cleanup.

## 7. R2 rotation trades cost dimensions

The default active segment limit is 4,194,304 bytes or 1,000 messages. Rotation performs one R2 upload for a **gapless operation range**. That range contains every operation between its first and last offsets, with no missing entries. Historical reads then use R2 instead of scanning hot operations.

R2 Standard storage costs $0.015 per gigabyte-month after the free allowance. Class A operations cost $4.50 per million after one million included. Class B operations cost $0.36 per million after 10 million included. Internet egress is free.

Smaller rotation thresholds create more objects and more Class A operations. Larger thresholds reduce object count but retain more SQLite rows and stored data. Operators should tune thresholds using actual message size, read distribution, and retention rather than assuming the smallest segment is cheapest.

**Lazy stream expiry** means expiry is checked only when something accesses the stream. It does not schedule deletion at the expiry time. Explicit deletion schedules R2 cleanup. Lazy expiry does not delete cold objects. Expiring streams can therefore continue to incur R2 storage charges.

An R2 **bucket lifecycle rule** deletes objects after a configured age. An **external sweeper** is operator-built software that lists and removes unreferenced objects. Neither is supplied by this repository's lazy-expiry path. One of them is required when expiry must bound cold-storage cost. A sweeper must preserve objects still referenced by live segment metadata.

## 8. Fan-out multiplies writes and requests

An **estuary** is a durable session stream that receives copies from source streams. Estuary subscribers are destination streams, not only notification addresses.

One source append with `N` estuary subscribers can create `N` destination appends. Each destination has its own object request, SQLite writes, live broadcasts, rotation checks, and metrics. Inline groups of 50 limit concurrent calls, not total work. Each inline destination remote procedure call has a 10,000-millisecond timeout.

Queue delivery sends at most 50 estuary identifiers per message. This is a message-size limit, not the inline concurrency limit. The payload is base64 encoded into every queue message. The consumer still performs all `N` destination appends. Queue delivery changes timing and failure handling. It does not reduce destination row writes.

```text
Destination appends = source appends × subscribers per source
Queue messages ≈ ceiling(subscribers ÷ 50) per source append
```

At 1,000 source appends per second with 200 subscribers, the system attempts 200,000 destination appends per second. Batching cannot make that total cheap. The main cost controls are fewer subscriptions, fewer source events, payload filtering, and application-level aggregation.

A failure outcome is a timeout, rejected call, or unsuccessful destination response other than a stale 404. Five consecutive inline failure outcomes open the circuit. It waits 60 seconds before another inline attempt. Queue fallback preserves attempted delivery and adds queue operations. Without a queue, open-circuit mode skips fan-out. That reduces spend during failure but loses destination updates.

The production fan-out function sends `X-Producer-Id`, `X-Producer-Epoch`, and `X-Producer-Seq`. The destination append parser expects `Producer-Id`, `Producer-Epoch`, and `Producer-Seq`. No production route renames them. The destination therefore does not activate the intended producer deduplication. Retries can append duplicates. Duplicate messages add row writes, broadcasts, storage, and downstream reads. See [Estuary publish and subscribe](09-estuary-publish-subscribe.md).

## 9. Alarms and cleanup are real work

Every estuary subscription calls `setExpiry`, which writes estuary information and sets an alarm. Cloudflare counts the alarm setting as a row write. The alarm invocation is a Durable Object request.

A **reverse link** is the estuary's record of a source stream. The alarm uses those records to remove the corresponding forward subscriber links in batches of 20. It then deletes the estuary stream and clears its `subscriptions` and `estuary_info` tables. Deleting rows and objects adds operation and storage work. Automatic expiry prevents indefinite session growth, but high subscription churn still produces cleanup cost.

Stream expiry uses no alarm. That avoids scheduled invocation charges, but it defers deletion until access and leaves R2 objects. This is a cost trade, not a free retention solution.

## 10. Cost-risk register

| Risk | Why cost grows | Code boundary or missing control | Operational action |
|---|---|---|---|
| Continuous idle long polls | Requests repeat every four seconds per client | Timeout responses are `no-store` | Prefer hibernated live mode or add client backoff |
| Many simultaneously active streams | Duration multiplies by object count | One object per stream | Consolidate hot streams and measure active objects |
| Large fan-out | One destination append per subscriber | Batches cap concurrency only | Limit subscriptions and aggregate events |
| JavaScript Object Notation arrays | Each value writes a row | Request batching does not reduce rows | Monitor rows per append |
| Repeated historical misses | R2 reads and object work repeat | Object coalescing lasts 100 milliseconds | Use the Content Delivery Network path and measure hit ratio |
| Lazy expiry | Cold objects can remain indefinitely | No R2 deletion in `getStream` expiry | Add bucket lifecycle or a sweeper |
| `waitUntil` fan-out and cleanup | Pending work can retain objects | Ten-second remote call timeout bounds one inline destination call | Track pending duration and failures |
| Slow live readers | Sends have no application backpressure | No check of `bufferedAmount`, the socket's queued-but-unsent byte count | Add connection and queue policies |
| Registry lookups | Every request can read project and stream metadata | No registry cache in middleware | Measure KV usage and cache safely |
| Duplicate fan-out retries | Header mismatch bypasses deduplication | `X-Producer-*` versus `Producer-*` | Correct names and add production-path tests |

## 11. Measurement checklist

A deployment should measure these values by stream and by account.

1. Worker requests and central processing unit milliseconds.
2. Durable Object requests and gigabyte-seconds.
3. Active object count, not only connection count.
4. SQLite rows read, rows written, and stored bytes.
5. R2 object count, stored bytes, Class A operations, and Class B operations.
6. Edge and CDN hit ratios separately.
7. Long-poll timeouts, immediate responses, and polls per client.
8. Live connections per stream and send failures.
9. Fan-out mode, subscriber count, destination writes, retries, and duplicates.
10. Expired streams, orphaned R2 objects, and alarm cleanup failures.

The `packages/loadtest` package can generate traffic and diagnose cache behavior. It does not prove a monthly price without these usage measurements and the current billing rules.

**Aha:** The strongest cost insight is not “use hibernation.” It is “align connection shape with object cardinality and request frequency.” Hibernation removes qualifying idle duration. Shared streams reduce active object count. Server-Sent Events avoid repeated idle polls. Fan-out still multiplies every write.

## Official sources and related documents

Official sources accessed on 2026-11-24:

- [Durable Objects pricing](https://developers.cloudflare.com/durable-objects/platform/pricing/)
- [Durable Object WebSocket guidance](https://developers.cloudflare.com/durable-objects/best-practices/websockets/)
- [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/)
- [R2 pricing](https://developers.cloudflare.com/r2/pricing/)

Read [Realtime and hibernation](06-realtime-and-hibernation.md) for connection mechanics. Read [Reads, caching, and long polls](05-reads-caching-and-long-polls.md) for cache behavior. Continue to [Security and configuration](11-security-and-configuration.md) for required resources and settings.

## Next document

Continue to [Security and configuration](11-security-and-configuration.md).
