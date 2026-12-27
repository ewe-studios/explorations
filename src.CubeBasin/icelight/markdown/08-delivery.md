# Decide whether a write can be retried

An acknowledgement means the ingest Worker finished a call to the stream binding. Validation, delivery and visibility have separate failure modes. A sender needs a stable key and a record of which stage succeeded.

## The write surface

Source `icelight/workers/event-ingest/src/index.ts:1`

```ts
import { createIngestApp } from './handler.js';

export default createIngestApp();
```

The entry file exports the application created by the handler. The environment arrives with each request. The runtime therefore determines which stream receives the events. The worker can build successfully without a stream and still fail every write.

Source `icelight/workers/event-ingest/src/handler.ts:10`

```ts
 * Matches Pipeline<T> from "cloudflare:pipelines"
 */
export interface PipelineBinding {
  send(records: FlattenedEvent[]): Promise<void>;
}

export interface IngestEnv {
  PIPELINE?: PipelineBinding;
  AUTH_ENABLED?: string;
  AUTH_TOKEN?: string;
  ALLOWED_ORIGINS?: string;
  /** Per-IP rate limit (wrangler `ratelimits`); requests pass through without it */
  RATE_LIMITER?: RateLimit;
}
```

The binding accepts an array of flattened records and returns a promise. The code has no per-record response from the binding. The type marks PIPELINE optional to allow a missing configuration to reach an explicit error branch. A successful health response does not imply the binding exists.

```mermaid
flowchart TD
    A["Incoming request"] --> B["Browser origin policy"]
    B --> C{"Write limit exceeded"}
    C -->|yes| D["429 with retry hint"]
    C -->|no| E["Body size check"]
    E --> F["Check configured write key"]
    F --> G{"Body and events valid"}
    G -->|no| H["400 and no send"]
    G -->|yes| I["Flatten records"]
    I --> J{"Binding resolves"}
    J -->|yes| K["Return accepted count"]
    J -->|no| L["500"]
```

The diagram follows a normal write with a declared size. A streaming body can fail later while the handler reads it. Browser preflight requests and health checks have different paths.

## Inspect the deployed defaults

The shared package exports default ingest configuration. The middleware instead reads Worker variables. The checked-in deployment template sets AUTH_ENABLED to the string true. The setup task installs AUTH_TOKEN. A bare local invocation with no variables disables this check. Record which of those environments a test exercises.

Source `icelight/packages/core/src/config.ts:31`

```ts
  compression?: 'zstd' | 'snappy' | 'gzip' | 'none';
  /** Roll interval in seconds (default: 60) */
  rollInterval?: number;
}

export const DEFAULT_INGEST_CONFIG: IngestConfig = {
  authEnabled: false,
  allowedOrigins: ['*'],
};
```

Source `icelight/workers/event-ingest/wrangler.jsonc:14`

```jsonc
    // so the rate limit below is what bounds abuse.
    "AUTH_ENABLED": "true"
    // ALLOWED_ORIGINS can be set to comma-separated list of origins
  },

  // Per-IP rate limit (period must be 10 or 60 seconds). Every accepted event is
  // billed by Basin Pipelines and makes later Basin SQL scans bigger.
  // namespace_id is any integer, unique per rate limiter in your account.
  "ratelimits": [
    { "name": "RATE_LIMITER", "namespace_id": "41001", "simple": { "limit": 300, "period": 60 } }
  ]
```

| Input | Read by | Behavior when missing |
|---|---|---|
| ALLOWED_ORIGINS | Browser origin middleware | Wildcard policy |
| RATE_LIMITER | Write middleware | No application rate check |
| CF-Connecting-IP | Limiter key selection | Shared key unknown |
| AUTH_ENABLED | Authentication configuration | Only string true enables checks |
| AUTH_TOKEN | Write credential comparison | 500 when enabled |
| PIPELINE | Delivery | 500 after successful validation |

The checked-in write limit is 300 requests per 60 seconds per key. A single accepted batch can carry many events. Track both requests and events. A browser key can be visible to its user. A shared key cannot establish that a claimed customer owns a transaction.

Source `icelight/workers/event-ingest/src/handler.ts:58`

```ts
  app.use("*", async (c, next) => {
    if (c.env.RATE_LIMITER && c.req.method === "POST") {
      const key = c.req.header("CF-Connecting-IP") ?? "unknown";
      const { success } = await c.env.RATE_LIMITER.limit({ key });
      if (!success) {
        c.header("Retry-After", "60");
        return c.json({ success: false, message: "Too many requests, try again in a minute" }, 429);
      }
    }
    await next();
  });
```

The limiter runs before authentication for POST requests. An exhausted key receives 429 and Retry-After set to 60. A sender should postpone the affected batch. An invalid token will not become valid by waiting. Diagnose 401 separately.

Source `icelight/workers/event-ingest/src/auth.ts:16`

```ts
export function extractToken(c: Context): string | null {
  const authHeader = c.req.header('Authorization');

  if (authHeader) {
    // Bearer token
    if (authHeader.startsWith('Bearer ')) {
      return authHeader.slice(7);
    }

    // Basic auth (RudderStack/Segment send write key as username)
    if (authHeader.startsWith('Basic ')) {
      try {
        const decoded = atob(authHeader.slice(6));
        const [username] = decoded.split(':');
        return username || null;
      } catch {
        return null;
```

extractToken first recognizes a bearer prefix. The Basic branch decodes the value and takes the part before the first colon. Invalid encoding returns null. An unrecognized scheme can fall through to the X-API-Key check. Once the middleware has a token it compares it to the configured value. It does not derive a tenant. Use the accepted token only as proof of the configured writer credential.

## Separate path defaults from event requirements

Source `icelight/workers/event-ingest/src/handler.ts:100`

```ts
  // Single event endpoints
  const singleEventTypes = [
    "track",
    "identify",
    "page",
    "screen",
    "group",
    "alias",
  ] as const;

  for (const eventType of singleEventTypes) {
    app.post(`/v1/${eventType}`, async (c) => {
      return handleSingleEventRequest(c, eventType);
    });

    // Also support without v1 prefix
    app.post(`/${eventType}`, async (c) => {
      return handleSingleEventRequest(c, eventType);
    });
```

Each listed event type gets a short path and a versioned path. Batch has its own two handlers. The query Worker proxy handles only the versioned prefix. A client reaching the proxy should use /v1/track or /v1/batch. The independent getEndpointType helper lowercases paths and tests suffixes. The route registration above uses literal paths. Do not infer support for arbitrary prefixes from that helper.

Source `icelight/workers/event-ingest/src/batch.ts:26`

```ts

  // Set type if provided (for typed endpoints like /v1/track)
  if (eventType && !event.type) {
    event.type = eventType;
  }

  // Generate messageId if not present
  if (!event.messageId) {
    event.messageId = generateMessageId();
  }

  const validation = validateEvent(event);
  if (!validation.valid) {
    return { success: false, events: [], errors: validation.errors };
  }
```

A single-event request fills type only when the body has no truthy type. A body carrying type page sent to /track therefore follows page validation. The local contract test observed a page record on the binding. Decide whether to reject conflicting types in the product gateway. The server can otherwise label a chart differently from the path in a request log.

| Type | Additional required input | Column available for analysis | Information that needs separate treatment |
|---|---|---|---|
| track | event | event and properties | Payment status and business identity |
| identify | None | traits | Permission to retain profile attributes |
| page | None | name and properties | Top-level category is absent from the projection |
| screen | name | name and properties | Top-level category is absent from the projection |
| group | groupId | traits | No dedicated group_id |
| alias | previousId | New identity fields | No dedicated previous_id |

Every event must also supply userId or anonymousId. Both can be present. A valid shape does not prove an identity association. A trusted identity service must establish that relationship before attributing an anonymous funnel to an account.

Source `icelight/packages/core/src/validation.ts:34`

```ts
  // Type-specific validation
  if (e.type === 'track' && !e.event) {
    errors.push('Track events must have an event name');
  }

  if (e.type === 'group' && !e.groupId) {
    errors.push('Group events must have a groupId');
  }

  if (e.type === 'alias' && !e.previousId) {
    errors.push('Alias events must have a previousId');
  }

  if (e.type === 'screen' && !e.name) {
    errors.push('Screen events must have a name');
  }
```

The validator checks presence and type membership. It does not implement runtime validation for every nested field in the TypeScript interface. For example, a producer must still enforce the allowed names and types inside properties. Keep a versioned schema for properties that drive money, plan tier or experiment attribution.

## Trace two events through a batch

```mermaid
sequenceDiagram
    participant P as Producer
    participant H as Handler
    participant C as Core validation
    participant S as Stream binding
    P->>H: Batch with one missing identity
    H->>C: Validate whole array
    C-->>H: Error at index one
    H-->>P: 400 with errors
    P->>H: Corrected batch with two rows
    H->>C: Validate and flatten
    C-->>H: Shared receipt time
    H->>S: Send both rows
    S-->>H: Promise resolves
    H-->>P: Success and count two
```

Source `icelight/packages/core/src/validation.ts:65`

```ts

  if (!Array.isArray(b.batch)) {
    return { valid: false, errors: ['Batch must have a batch array'] };
  }

  if (b.batch.length === 0) {
    return { valid: false, errors: ['Batch cannot be empty'] };
  }

  for (let i = 0; i < b.batch.length; i++) {
    const result = validateEvent(b.batch[i]);
    if (!result.valid) {
      errors.push(...result.errors.map(err => `batch[${i}]: ${err}`));
    }
  }

  return { valid: errors.length === 0, errors };
```

The batch must be a nonempty array inside an object. Each element is validated independently. Errors receive the element index. One invalid element rejects the complete batch. The local test counts binding calls to prove that the good element did not escape before the bad element failed.

Source `icelight/workers/event-ingest/src/batch.ts:56`

```ts
  const validation = validateBatch(data);
  if (!validation.valid) {
    return { success: false, events: [], errors: validation.errors };
  }

  const batch = data as AnalyticsBatch;
  const receivedAt = new Date().toISOString();

  const events = batch.batch.map(event => {
    // Generate messageId if not present
    if (!event.messageId) {
      event.messageId = generateMessageId();
    }
    return flattenEvent(event, receivedAt);
  });

  return { success: true, events, errors: [] };
}
```

A valid batch gets one receipt time. Missing message identifiers are generated while mapping the array. The generated value combines the current time and a random component. Replaying a request without its original identifier can produce a different value. Replaying with a stable identifier preserves the key but still sends another row.

Source `icelight/packages/core/src/validation.ts:128`

```ts
export function flattenEvent(event: AnalyticsEvent, receivedAt: string): FlattenedEvent {
  const receivedAtIso = toIsoString(receivedAt) || new Date().toISOString();

  return {
    message_id: event.messageId || generateMessageId(),
    type: event.type,
    user_id: event.userId || null,
    anonymous_id: event.anonymousId || null,
    event: 'event' in event ? event.event : null,
    name: 'name' in event ? event.name || null : null,
    properties: 'properties' in event ? event.properties || null : null,
    traits: 'traits' in event ? event.traits || null : null,
    context: event.context || null,
    timestamp: toIsoString(event.timestamp) || receivedAtIso,
    sent_at: toIsoString(event.sentAt),
    received_at: receivedAtIso,
  };
}
```

The projection supplies exactly the fields expected by the stream template. It does not copy every property from the incoming object. It omits originalTimestamp and integrations. It takes sentAt from each event. A sentAt on the batch alone leaves sent_at null. A receipt time is a server observation. It cannot restore a missing occurrence time for a delayed event.

**Key insight.** One malformed record prevents any send. A lost response after send creates a different uncertainty. The producer cannot tell whether a durable downstream row exists. Record the attempt, retry with the same business identifier and reconcile before publishing a customer total. Treat a repeated key with conflicting contents as a separate investigation.

## Diagnose errors at the receiver

Source `icelight/workers/event-ingest/src/handler.ts:177`

```ts
async function sendToPipeline(c: IngestContext, events: FlattenedEvent[]) {
  // Check if pipeline binding exists
  if (!c.env.PIPELINE) {
    console.error("PIPELINE binding is not configured");
    return c.json(
      {
        success: false,
        message: "Pipeline not configured",
      } satisfies IngestResponse,
      500,
    );
  }

  try {
    await c.env.PIPELINE.send(events);
    console.log(
      `[ingest] Successfully sent ${events.length} events to pipeline`,
    );
```

A missing binding and a rejected send both return 500. Inspect message and deployment rather than repeatedly trying a broken configuration. Preserve the original batch and the return status. Do not put customer properties in retry logs. On successful delivery the response includes success and count. A sender expecting individual acknowledgements must maintain its own records.

A request above two mebibytes can be rejected by the declared-length check. In the local test the same oversized body with no length header failed while reading. The catch around c.req.json returned the invalid-body response. The test observed 413 and 400 respectively with Hono 4.11.4. Keep the body comfortably below the smallest limit on the chosen path. The demo proxy enforces a smaller 64-kibibyte bound.

## Continue

[Read the stored rows](09-read-contract.md) · [Deployment settings](11-setup.md) · [Core package](03-icelight-core.md)
