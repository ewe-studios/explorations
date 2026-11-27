# Producers, expiry, and errors

Producer epochs and sequences make retries safe and reject stale writers. Stream expiry is checked on access, not by a stream alarm. All protocol errors use one machine-readable envelope with `Cache-Control: no-store`.

## Producer identity and headers

An idempotent producer sends three headers together.

| Header | Rule |
|---|---|
| `Producer-Id` | One to 256 characters from letters, digits, underscore, hyphen, colon, and period |
| `Producer-Epoch` | A non-negative integer from zero through 9,007,199,254,740,991, the JavaScript safe-integer maximum |
| `Producer-Seq` | A non-negative integer within the same range, starting at zero for a new producer or epoch |

Missing one header returns `PRODUCER_HEADERS_INCOMPLETE`. Invalid identifiers, non-integers, and overflow have distinct error codes. The parser returns no producer when all three headers are absent.

```ts
// packages/server/src/http/v1/streams/shared/producer.ts:34-52
export function parseProducerHeaders(
  request: Request,
): { value?: ProducerInput; error?: Response } | null {
  const id = request.headers.get(HEADER_PRODUCER_ID);
  const epochStr = request.headers.get(HEADER_PRODUCER_EPOCH);
  const seqStr = request.headers.get(HEADER_PRODUCER_SEQ);

  const any = id || epochStr || seqStr;
  if (!any) return null;

  if (!id || !epochStr || !seqStr) {
    return {
      error: errorResponse(
        400,
        ErrorCode.PRODUCER_HEADERS_INCOMPLETE,
        "Producer headers must be provided together",
      ),
    };
  }
```

The epoch identifies a producer generation. A client starts a new epoch after losing its sequence state. The sequence identifies a write within that generation. The stream stores the latest accepted sequence and offset for each producer.

## Evaluation order and outcomes

`evaluateProducer` returns `ok`, `duplicate`, or `error`. It checks `last_updated` when that producer next writes. State idle for more than seven days is deleted lazily during that request and treated as new. There is no background producer sweep.

A new producer must start at sequence zero. A late retry with its old nonzero sequence is therefore rejected with `PRODUCER_SEQ_MUST_START_AT_ZERO`. The client must deliberately restart at zero instead of assuming permanent deduplication.

The decision table is complete.

| Existing state | Request | Result |
|---|---|---|
| None | Any epoch, sequence zero | Accept as new |
| None | Sequence not zero | 400 `PRODUCER_SEQ_MUST_START_AT_ZERO` |
| Present | Lower epoch | 403 `STALE_PRODUCER_EPOCH` with current `Producer-Epoch` |
| Present | Higher epoch, sequence zero | Accept as a new generation |
| Present | Higher epoch, nonzero sequence | 400 `PRODUCER_SEQ_MUST_START_AT_ZERO` |
| Same epoch | Sequence at or below stored sequence | Duplicate, no new write |
| Same epoch | Sequence greater than stored plus one | 409 `PRODUCER_SEQUENCE_GAP` |
| Same epoch | Sequence exactly stored plus one | Accept |

```ts
// packages/server/src/http/v1/streams/shared/producer.ts:118-149
if (producer.epoch < existing.epoch) {
  const res = errorResponse(403, ErrorCode.STALE_PRODUCER_EPOCH, "stale producer epoch");
  res.headers.set(HEADER_PRODUCER_EPOCH, existing.epoch.toString());
  return { kind: "error", response: res };
}

if (producer.epoch > existing.epoch) {
  if (producer.seq !== 0) {
    return {
      kind: "error",
      response: errorResponse(
        400,
        ErrorCode.PRODUCER_SEQ_MUST_START_AT_ZERO,
        "Producer-Seq must start at 0 for new epoch",
      ),
    };
  }
  return { kind: "ok", state: existing };
}

if (producer.seq <= existing.last_seq) {
  return { kind: "duplicate", state: existing };
}

if (producer.seq !== existing.last_seq + 1) {
  const res = errorResponse(409, ErrorCode.PRODUCER_SEQUENCE_GAP, "producer sequence gap");
  res.headers.set(HEADER_PRODUCER_EXPECTED_SEQ, (existing.last_seq + 1).toString());
  res.headers.set(HEADER_PRODUCER_RECEIVED_SEQ, producer.seq.toString());
  return { kind: "error", response: res };
}

return { kind: "ok", state: existing };
```

A sequence-gap response includes `Producer-Expected-Seq` and `Producer-Received-Seq` response headers. A stale-epoch response carries the current value in its `Producer-Epoch` response header.

A duplicate response carries the producer's recorded offset in `Stream-Next-Offset`. It also carries `Producer-Epoch` and `Producer-Seq` response headers. The 204 response has no body. It does not execute another append batch.

```mermaid
flowchart TD
    A[Producer headers] --> B{Existing unexpired state?}
    B -->|No| C{Sequence is zero?}
    C -->|Yes| OK[Accept]
    C -->|No| E1[400 must start at zero]
    B -->|Yes| D{Epoch comparison}
    D -->|Lower| E2[403 stale epoch]
    D -->|Higher| C
    D -->|Same| E{Sequence comparison}
    E -->|At or below stored| DUP[Return duplicate response]
    E -->|Stored plus one| OK
    E -->|Other higher value| E3[409 sequence gap]
```

## Concrete retry example

Assume producer `worker-a`, epoch four, sequence zero appends `hello`. The stored row has epoch four, last sequence zero, and last offset five.

- A network retry with the same three headers is a duplicate. It returns offset five without writing a second operation.
- A request with sequence one appends the next message and updates the row.
- A request with sequence three returns 409 and identifies expected sequence two.
- A request with epoch three returns 403 and identifies current epoch four.
- A request with epoch five and sequence zero starts a new generation.

**Fan-out** copies one source-stream append into many destination streams. It intends to use the same mechanism with producer identifier `fanout:{streamId}`. The production fan-out function writes `X-Producer-Id`, `X-Producer-Epoch`, and `X-Producer-Seq`. The append parser reads `Producer-Id`, `Producer-Epoch`, and `Producer-Seq` without the `X-` prefix. No translation exists in the production route. Current production fan-out therefore does not activate this deduplication path. The test worker translates the headers to the expected names, which can conceal the mismatch. [Estuary publish and subscribe](09-estuary-publish-subscribe.md) explains the destination flow.

## Stream expiry

Creation accepts either `Stream-TTL` or `Stream-Expires-At`. A time-to-live value is a non-negative integer string without leading zeroes. An absolute expiry accepts strings recognized by `Date.parse`. Both headers together return `TTL_EXPIRES_MUTUALLY_EXCLUSIVE`.

Creation computes and stores `expires_at` for either form. A relative time-to-live value therefore becomes an absolute deadline. A repeated create of the same stream identifier must match the original expiry configuration. A mismatch returns 409 `STREAM_TTL_MISMATCH`.

```ts
// packages/server/src/http/shared/expiry.ts:58-75
export function remainingTtlSeconds(meta: ExpiryMeta): number | null {
  if (meta.expires_at === null) return meta.ttl_seconds;
  const remainingMs = meta.expires_at - Date.now();
  return Math.max(0, Math.floor(remainingMs / 1000));
}

export function cacheControlFor(meta: ExpiryMeta): string {
  const remaining = remainingTtlSeconds(meta);
  if (remaining === null) return "public, max-age=60, stale-while-revalidate=300";
  if (remaining <= 0) return "no-store";
  const maxAge = Math.min(60, remaining);
  return `public, max-age=${maxAge}`;
}

export function isExpired(meta: ExpiryMeta): boolean {
  if (meta.expires_at === null) return false;
  return Date.now() >= meta.expires_at;
}
```

Responses include remaining seconds and the absolute expiry where present. Cache lifetime never exceeds the remaining stream lifetime. An idempotent create must match the original expiry configuration.

## Lazy deletion and its limit

`StreamDO` has no `alarm` method. `getStream` checks expiry whenever a request loads metadata. An expired stream is deleted and the request then sees no stream.

```ts
// packages/server/src/http/v1/streams/index.ts:134-144
private async getStream(streamId: string): Promise<StreamMeta | null> {
  const result = await this.storage.getStream(streamId);

  if (!result) return null;
  if (isExpired(result)) {
    await this.deleteStreamData(streamId);
    return null;
  }

  return result;
}
```

Lazy deletion clears stream tables and attempts deletion from the Cloudflare Key-Value registry three times. That registry stores project and stream metadata. Backoff is 100 milliseconds and then 200 milliseconds. A final failure is logged after local deletion has already occurred.

Lazy deletion does not list or remove R2 segments. A stream that expires without another access remains stored. A later access can still leave cold objects behind. Operators need an external cleanup policy if expiry must bound storage.

`EstuaryDO` is the Durable Object for one destination session stream in the fan-out interface. A subscription links that estuary to source streams. It sets an alarm during subscription. Its alarm removes source links and calls explicit stream deletion. That path does remove R2 objects through the delete handler.

```mermaid
flowchart TD
    A[Stream has expires_at] --> B{Another access occurs?}
    B -->|No| C[SQLite, registry, and R2 remain]
    B -->|Yes| D[getStream detects expiry]
    D --> E[Delete SQLite stream tables]
    E --> F[Retry registry deletion]
    F --> G[Return stream not found]
    E --> H[Existing R2 objects are not removed]
```

## Error envelope and catalog

`errorResponse` returns JavaScript Object Notation with two fields.

```json
{
  "code": "STREAM_NOT_FOUND",
  "error": "stream not found"
}
```

The `ErrorCode` enumeration has 40 values at this commit. `HttpError` carries a status, code, message, and optional prebuilt response. `errorToResponse` preserves that response or constructs one. Unknown errors become status 500 with `INTERNAL_ERROR`.

| Category | Codes |
|---|---|
| Authentication | `UNAUTHORIZED`, `FORBIDDEN` |
| Missing records | `STREAM_NOT_FOUND`, `PROJECT_NOT_FOUND` |
| Input and offsets | `INVALID_OFFSET`, `EMPTY_BODY`, `EMPTY_JSON_ARRAY`, `EMPTY_QUERY_PARAM`, `INVALID_CONTENT_LENGTH`, `CONTENT_LENGTH_MISMATCH`, `CONTENT_TYPE_REQUIRED`, `MISSING_PROJECT_OR_STREAM_ID`, `INVALID_JSON`, `OFFSET_REQUIRED`, `OFFSET_BEYOND_TAIL` |
| Limits | `PAYLOAD_TOO_LARGE`, `STORAGE_QUOTA_EXCEEDED` |
| Stream conflicts | `CONTENT_TYPE_MISMATCH`, `STREAM_CLOSED`, `STREAM_CLOSED_STATUS_MISMATCH`, `STREAM_TTL_MISMATCH`, `STREAM_SEQ_REGRESSION` |
| Producers | `STALE_PRODUCER_EPOCH`, `PRODUCER_SEQUENCE_GAP`, `PRODUCER_SEQ_MUST_START_AT_ZERO`, `PRODUCER_HEADERS_INCOMPLETE`, `PRODUCER_ID_INVALID`, `PRODUCER_EPOCH_SEQ_NOT_INTEGERS`, `PRODUCER_EPOCH_SEQ_OVERFLOW`, `PRODUCER_EVAL_FAILED` |
| Expiry | `TTL_EXPIRES_MUTUALLY_EXCLUSIVE`, `INVALID_TTL`, `INVALID_EXPIRES_AT` |
| Server | `INTERNAL_ERROR`, `SEGMENT_UNAVAILABLE`, `SEGMENT_MISSING`, `SEGMENT_TRUNCATED`, `BATCH_BUILD_FAILED` |
| Realtime | `TOO_MANY_SSE_CONNECTIONS`, `WEBSOCKET_UPGRADE_REQUIRED` |

`TOO_MANY_SSE_CONNECTIONS` exists in the catalog. The declared default client limit is 10,000, but the current bridge path does not enforce it.

**Aha:** Producer state expiry changes retry semantics after seven days. A very late retry can become a new producer sequence and must restart at zero. Applications that keep retry state longer than seven days must persist and renew their producer strategy rather than assuming permanent deduplication.

## Related documents and next step

Read [Write lifecycle](04-write-lifecycle.md) for producer use during mutation. [SQLite, R2, and rotation](07-sqlite-r2-and-rotation.md) explains cold objects left by lazy expiry. Continue to [Estuary publish and subscribe](09-estuary-publish-subscribe.md) for alarm-driven cleanup and idempotent fan-out.

## Next document

Continue to [Estuary publish and subscribe](09-estuary-publish-subscribe.md).
