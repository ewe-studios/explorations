# Follow one event from the application to the stream

Send a stable event identifier from the producer. The ingest Worker can generate one when absent. If the producer retries after losing the response, the generated value can change.

```mermaid
flowchart TD
    N0["POST track"] --> N1["Rate and size checks"] --> N2["Authentication"] --> N3["Validation"] --> N4["Flatten"] --> N5["Pipeline send"]
```

## Single-event request

The following example targets the ingest Worker directly. Use a server-side sender for a trusted purchase. The authentication middleware accepts a bearer token, a Basic username or the API key header. It checks a configured shared token when AUTH_ENABLED equals the string true.

```http
POST /v1/track HTTP/1.1
Content-Type: application/json
Authorization: Bearer <ingest-token>

{"messageId":"m-17","userId":"u-9","event":"Purchase Completed","timestamp":"2026-10-01T10:00:00Z","properties":{"revenue":50}}
```


Source `icelight/workers/event-ingest/src/batch.ts:25`

```ts
  const event = data as Record<string, unknown>;

  // Set type if provided (for typed endpoints like /v1/track)
  if (eventType && !event.type) {
    event.type = eventType;
  }
```

The handler fills a missing type from the path. An explicit conflicting type survives that step. Enforce agreement at the product boundary. The validator requires a user or anonymous identifier. It checks six types. A track needs an event name. A group needs groupId. An alias needs previousId. A screen needs a name. Page and identify have no additional required field in this validator.


Source `icelight/packages/core/src/validation.ts:128`

```ts
export function flattenEvent(event: AnalyticsEvent, receivedAt: string): FlattenedEvent {
  const receivedAtIso = toIsoString(receivedAt) || new Date().toISOString();

  return {
    message_id: event.messageId || generateMessageId(),
    type: event.type,
    user_id: event.userId || null,
```

The outgoing row contains message_id m-17, user_id u-9, type track and the original event name. The timestamp becomes 2026-10-01T10:00:00.000Z. Properties remain nested. A missing sent_at becomes null. The Worker supplies received_at. A numeric timestamp uses milliseconds. A malformed date string falls back to receipt time. Detect and count that condition upstream to prevent false daily peaks.



```mermaid
flowchart TD
    N0["Batch with invalid row"] --> N1["Indexed validation errors"] --> N2["Reject batch"]
```

**Key insight.** The validator requires groupId and previousId for their respective types. The flattened projection has no dedicated fields for either. A valid alias alone cannot reconstruct the identity graph from this table. Preserve approved identity links in a restricted mapping table if the product needs them.

## Batch and failure contract

Use `POST /v1/batch` with `{"batch":[{"type":"track","anonymousId":"a","event":"Viewed"}]}`. Each member supplies its own type. The validator reports the index of a bad member. A single bad member prevents the map and send. The batch shares one receipt time.


Source `icelight/workers/event-ingest/src/handler.ts:187`

```ts
    );
  }

  try {
    await c.env.PIPELINE.send(events);
    console.log(
      `[ingest] Successfully sent ${events.length} events to pipeline`,
```

| Result | Meaning | Sender action |
|---|---|---|
| 200 and success with count | The send call resolved | Store delivery acknowledgement |
| 400 | Invalid input | Repair or quarantine the record |
| 401 | Missing or incorrect token when enabled | Correct sender credentials |
| 413 | Request exceeds the body limit | Split the batch and preserve identifiers |
| 429 | Configured limiter refused the call | Delay and retry with jitter |
| 500 | Configuration or send failure | Inspect bindings and retain pending records |

The direct Worker limits bodies to 2,097,152 bytes. The query Worker demo proxy applies a separate 65,536 byte limit. See `icelight/workers/event-ingest/src/handler.ts:26` and `icelight/workers/query-api/src/query/handler.ts:126`. A proxy can use the INGEST_API service binding or INGEST_API_URL. In public demo mode it can supply its own ingest credential. Keep that mode out of a private deployment.

**Measured size errors.** In the local Hono 4.11.4 test, a declared oversized body returned 413. The same request without Content-Length returned 400. The stream failed during the read. The catch block at `icelight/workers/event-ingest/src/handler.ts:155` classified that failure as invalid input. Preserve the payload size and server response when diagnosing a 400.

An envelope-level sentAt in a batch does not populate sent_at on each row. Supply the field on each event if transport latency matters. The [ingest contract](../icelight/markdown/08-delivery.md) separates the validator, write binding and error paths.

## Continue

[Product guide](README.md) · [All repositories](../README.md) · [Next chapter](03-iceberg.md)
