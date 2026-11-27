# Estuary publish and subscribe

An estuary is a durable session stream that receives copies from source streams. **Fan-out** means one source append is copied to many destination streams. Two additional Durable Objects store subscription links. A **forward link** records an estuary in the source's subscriber object. A **reverse link** records a source in the estuary's link object. Fan-out reuses ordinary stream appends. At this commit, a producer-header mismatch defeats the intended destination deduplication.

Two object names are easy to confuse. The estuary **content** is an ordinary `StreamDO` named `projectId/estuaryId`. The reverse-link record is a separate `EstuaryDO` named after the same estuary. The `EstuaryDO` alarm controls cleanup.

## Estuary interface

The outer Worker exposes four management routes.

| Route | Method | Result |
|---|---|---|
| `/v1/estuary/subscribe/{projectId}/{streamId}` | `POST` | Creates or touches an estuary and adds a source subscription |
| Same path | `DELETE` | Removes forward and reverse subscription links |
| `/v1/estuary/{projectId}/{estuaryId}` | `GET` | Returns estuary path, content type, and source identifiers |
| Same path | `DELETE` | Deletes the estuary stream |

The subscribe and unsubscribe body contains `estuaryId`. The path names the source project and stream; the body names the destination estuary. An estuary may subscribe to many sources, and `DELETE` on one source path removes only that source. Identifiers allow letters, digits, underscore, hyphen, colon, and period. The default expiry is 86,400 seconds, or 24 hours. `ESTUARY_TTL_SECONDS` overrides it with a positive integer. A subscribe touch refreshes the expiry.

A subscribe response contains `estuaryId`, `streamId`, `estuaryStreamPath`, `expiresAt`, and `isNewEstuary`. `estuaryStreamPath` is the stream address for reading the estuary's combined content. There is no separate publish route. Publishing is an ordinary append to the source stream; [Write lifecycle](04-write-lifecycle.md) defines that operation.

## Subscription sequence

`subscribeToStream` performs these operations.

1. Validate the estuary identifier and calculate expiry.
2. Read source metadata to prove existence and obtain content type.
3. Send an internal `PUT` to create or touch the estuary stream.
4. Write non-public registry metadata for a new estuary.
5. Verify that an existing estuary has the same content type.
6. Add the estuary to the source's `StreamSubscribersDO`.
7. Add the source to the estuary's `EstuaryDO` and set its alarm.
8. Record metrics and return the stream path.

```ts
// packages/server/src/http/v1/estuary/subscribe/index.ts:61-82
// 4. Create/touch estuary stream with same content type
const estuaryDoKey = `${projectId}/${estuaryId}`;
const estuaryStreamStub = env.STREAMS.get(
  env.STREAMS.idFromName(estuaryDoKey),
) as DurableObjectStub<StreamDO>;

const putRequest = new Request(`https://do/v1/stream/${estuaryDoKey}`, {
  method: "PUT",
  headers: { "Content-Type": contentType },
  body: JSON.stringify({ expiresAt }),
});
const putResponse = await estuaryStreamStub.routeStreamRequest(estuaryDoKey, putRequest);

const isNewEstuary = putResponse.status === 201;

// 5. Write stream metadata to REGISTRY on creation
if (isNewEstuary && env.REGISTRY) {
  await putStreamMetadata(env.REGISTRY, estuaryDoKey, {
    public: false,
    content_type: contentType,
  });
}
```

If adding the forward subscriber fails, a newly created estuary is deleted as rollback. A rollback failure is logged. Adding the reverse link and setting expiry happen afterward. There is no transaction across the three objects.

The internal `PUT` carries `{"expiresAt":...}` as its body. It does not use `Stream-Expires-At`. On a new estuary, this body follows normal create-with-initial-data behavior and becomes initial stream content. The `EstuaryDO` alarm, not the stream metadata expiry field, controls cleanup.

An estuary can only subscribe to sources with one content type. A later source with another content type causes an error. This preserves a single response content type for the combined stream.

```mermaid
sequenceDiagram
    participant C as Client
    participant W as Worker
    participant S as Source StreamDO
    participant E as Estuary content StreamDO
    participant F as Source StreamSubscribersDO
    participant R as EstuaryDO link record
    C->>W: Subscribe estuary to source
    W->>S: getStreamMeta
    W->>E: PUT initial estuary stream
    W->>F: addSubscriber
    W->>R: addSubscription and setExpiry
    W-->>C: Estuary path and expiry
```

## Stored relationships

The source subscriber object has a `subscribers` table. Its primary key is `estuary_id`, with `subscribed_at`. A `fanout_state` table stores `next_seq`. The object name is `projectId/streamId`.

The estuary object has a `subscriptions` table. Its primary key is `stream_id`, with `subscribed_at`. An `estuary_info` row stores project and estuary identifiers. The object name is `projectId/estuaryId`.

No per-subscriber read cursor exists in these tables. Each estuary is an ordinary durable stream. Its readers keep their own offsets. The fan-out sequence is a write identifier, not a consumer cursor.

## Source append and fan-out selection

After the source hot-log commit and live notifications, `triggerFanout` runs through `waitUntil`. It calls `fanoutOnly` on the source's subscriber object. Fan-out failure does not fail the source append.

`fanoutOnly` first reads subscriber identifiers. No subscribers returns mode `skipped`. Otherwise, it increments and persists the fan-out sequence. The intended producer identifier is `fanout:{streamId}`, epoch one, and the previous sequence value.

```ts
// packages/server/src/http/v1/estuary/stream-subscribers-do.ts:109-126
// Track fanout sequence for producer-based deduplication
const fanoutSeq = this.nextFanoutSeq;
this.nextFanoutSeq++;
await this.storage.persistFanoutSeq(this.nextFanoutSeq);

const producerHeaders = {
  producerId: `fanout:${streamId}`,
  producerEpoch: "1",
  producerSeq: fanoutSeq.toString(),
};

// Decide: queue vs inline fanout
const threshold = this.env.FANOUT_QUEUE_THRESHOLD
  ? Number.parseInt(this.env.FANOUT_QUEUE_THRESHOLD, 10)
  : FANOUT_QUEUE_THRESHOLD;

const useQueue =
  this.env.FANOUT_QUEUE && subscriberIds.length > threshold && this.shouldAttemptInlineFanout();
```

The default queue threshold is 200. The condition uses strictly greater than 200. A queue binding must exist and the circuit must permit inline attempts. Queue messages carry at most 50 estuary identifiers and one base64 payload. Enqueue returns an optimistic success count before destination writes occur.

Without queue delivery, inline fan-out uses groups of 50 concurrent calls. Batches execute sequentially. Each call has a 10,000-millisecond timeout. A destination 404 marks the estuary stale. Other errors count as failures. Stale identifiers are removed from the forward table.

## Delivery mechanics and the header defect

The shared `fanoutToSubscribers` function creates a synthetic `POST` for every destination. It clones the payload because array buffers transfer across remote procedure call boundaries. It then calls `routeStreamRequest`.

```ts
// packages/server/src/http/v1/estuary/publish/fanout.ts:58-73
const headers = new Headers({ "Content-Type": contentType });
if (producerHeaders) {
  headers.set("X-Producer-Id", producerHeaders.producerId);
  headers.set("X-Producer-Epoch", producerHeaders.producerEpoch);
  headers.set("X-Producer-Seq", producerHeaders.producerSeq);
}

const request = new Request(`https://do/v1/stream/${doKey}`, {
  method: "POST",
  headers,
  // Clone payload — ArrayBuffers are transferred across RPC boundaries,
  // so each routeStreamRequest call needs its own copy.
  body: payload.slice(0),
});

return withTimeout(stub.routeStreamRequest(doKey, request), rpcTimeoutMs);
```

The production append parser reads `Producer-Id`, `Producer-Epoch`, and `Producer-Seq`. It does not read these `X-` names. No production middleware renames them. The intended fan-out deduplication is therefore inactive at this commit.

The implementation test worker has a separate fan-out helper that writes `Producer-Id`, `Producer-Epoch`, and `Producer-Seq`. Tests through that helper do not prove the production `X-` path. Queue retries and duplicate inline attempts can append duplicate destination messages.

This defect changes the delivery assessment. The architecture targets at-least-once delivery with idempotent writes. The current production code provides possible duplicate appends unless another unseen adapter rewrites headers. The explored source contains no such adapter.

## Circuit breaker

The subscriber object holds circuit state in memory. Its states are `closed`, `open`, and `half-open`.

- Zero failures close the circuit and reset the count.
- Five consecutive inline failure outcomes open it.
- An open circuit waits 60,000 milliseconds before allowing a half-open attempt.
- Partial success during half-open closes it.
- An open circuit uses the queue when bound.
- Without a queue, an open circuit skips fan-out and reports every subscriber as failed.

The circuit state is not persisted. Object eviction resets it. The persisted fan-out sequence survives, but the production header mismatch prevents that sequence from protecting destinations.

```mermaid
flowchart TD
    A[Source append committed] --> B{Subscriber count}
    B -->|Zero| Z[Skip]
    B -->|Above 200, queue bound, circuit closed| Q[Queue batches of 50]
    B -->|Other cases| C{Circuit permits inline?}
    C -->|No, queue bound| Q
    C -->|No, no queue| S[Skip and report failures]
    C -->|Yes| I[Inline batches of 50]
    I --> U[Update circuit and remove stale estuaries]
    Q --> D[Queue consumer calls same fan-out function]
    I --> X[X-Producer headers are not parsed]
    D --> X
```

## Queue acknowledgement

The queue consumer decodes base64 and calls `fanoutToSubscribers`. It removes stale identifiers. It calculates server errors as total failures minus stale destinations. Positive server errors cause `message.retry()`. Otherwise, it acknowledges the message.

The Wrangler consumer configuration has `max_batch_size = 10`, `max_batch_timeout = 1`, and `max_retries = 3`. The dead-letter queue is `subscription-fanout-dlq`. Messages are processed sequentially inside each platform batch.

## Estuary expiry and deletion

`EstuaryDO.setExpiry` stores its information row and sets an alarm. The alarm loads reverse source links. It removes the estuary from each source subscriber object in batches of 20. It then calls explicit deletion on the estuary stream and clears local tables.

```ts
// packages/server/src/http/v1/estuary/index.ts:31-34
async setExpiry(project: string, estuaryId: string, ttlSeconds: number): Promise<void> {
  await this.storage.setEstuaryInfo(project, estuaryId);
  await this.ctx.storage.setAlarm(Date.now() + ttlSeconds * 1000);
}
```

Errors during reverse-link removal or stream deletion are logged. Local cleanup still runs after those attempts. A failed forward-link removal can therefore leave stale source references until a later 404 prunes them.

**Aha:** The publish-subscribe layer is an application over durable streams, not another transport. Its main scalability lever is also its main cost multiplier. Every source payload becomes one destination append per estuary. Batching and queues control concurrency, but they do not reduce the number of destination writes.

## Related documents and next step

Read [Producers, expiry, and errors](08-producers-expiry-and-errors.md) for the intended deduplication rules. [Cloudflare cost controls](10-cloudflare-cost-controls.md) analyzes fan-out multiplication. [Critical assessment](15-critical-assessment.md) collects the header and configuration defects.

## Next document

Continue to [Cloudflare cost controls](10-cloudflare-cost-controls.md).
