# 3. Follow a checkout from the product into Iceberg

Your bookings table shows four sales. It cannot tell you how many people tried to buy a session and gave up. To learn that, record the attempt at the moment it happens. A useful event describes something that already occurred, its subject, its time and the evidence you will need later.

## Write a tracking plan before adding code

Here is a proposed contract for a coaching product. The booking demo does not emit these events automatically. Agree on the trigger with the product team and the engineer who owns the state change.

| Event | Producer and trigger | Key | Mistake to avoid |
|---|---|---|---|
| Coach Viewed | Product UI after the profile becomes visible | View ID and coach ID | A background fetch counts as a visit |
| Checkout Started | Server after creating a checkout attempt | Attempt ID | Every form render creates another start |
| Purchase Completed | Server after verifying the business transition | Order ID and attempt ID | A refresh of a thank-you page creates another sale |
| Booking Cancelled | Booking service after a committed cancellation | Booking ID and change ID | Assuming every cancellation includes a refund |
| Refund Posted | Payment integration after a verified refund | Refund ID and order ID | Two partial refunds collapse into one |

A message ID identifies a delivery that may be retried. An order ID identifies the business purchase. An attempt ID links the beginning and end of checkout. A user ID groups many attempts. Keep them separate. Give a retry the same message ID. Give a real second transaction a new business key. Store the authenticated organization alongside these identities in a trusted service. A caller-supplied property alone is unsafe for access decisions.

## Choose an endpoint

The ingest Worker registers six single-event types. Use `track` for a business action, `page` for a web page and `screen` for a mobile screen. Use `identify` for a user profile, `group` for a relationship with an account and `alias` for an identity relationship. Treat these last two as intentions until you verify which fields survive flattening. An endpoint accepting an alias does not by itself merge historical users.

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
```

The following is an example body for `POST /v1/batch` on the ingest service. The first event starts one attempt. Seven minutes later the second confirms a purchase. In a real producer create the two records when the actions occur. Sending them together here makes their relationship easy to inspect.

```json
{
  "batch": [
    {
      "type": "track", "event": "Checkout Started",
      "userId": "learner-7", "messageId": "lesson-start-001",
      "timestamp": "2026-10-01T10:00:00Z",
      "properties": {"attemptId": "a17", "product": "intro"}
    },
    {
      "type": "track", "event": "Purchase Completed",
      "userId": "learner-7", "messageId": "lesson-paid-001",
      "timestamp": "2026-10-01T10:07:00Z",
      "properties": {"attemptId": "a17", "orderId": "o19", "revenue": 50, "currency": "USD"}
    }
  ]
}
```

For an isolated test deployment, save the JSON as `events.json`. Set `INGEST_URL` to your own ingest origin and supply its write credential through your local secret management. Use synthetic identifiers. A repeated run can create more rows. Pick new IDs for each independent test and keep the same IDs only for intentional retry tests.

```sh
curl -i "$INGEST_URL/v1/batch"   -H "Authorization: Bearer $INGEST_WRITE_TOKEN"   -H 'Content-Type: application/json' --data-binary @events.json
```

The local contract harness demonstrates two different failures of intuition. A batch containing one invalid object is rejected before a send. Two copies of a valid object both reach the pipeline binding. Client code should repair a malformed record first. Replaying a previously accepted batch needs a deduplication strategy at the destination.

Source `icelight/workers/event-ingest/src/handler.ts:137`

```ts

  const result = processBatch(body);
  if (!result.success) {
    return c.json(
      { success: false, errors: result.errors } satisfies IngestResponse,
      400,
    );
  }

  return sendToPipeline(c, result.events);
}
```

```mermaid
flowchart TD
 A[Receive batch] --> B{Validation succeeds?}
 B -->|No| C[Return validation failure]
 B -->|Yes| D{Pipeline binding exists?}
 D -->|No| E[Configuration failure]
 D -->|Yes| F[Await send]
 F --> G[Success or send failure]
```

Read the boundary carefully. The handler awaits a send. It does not issue a historical SELECT to confirm that a new table snapshot is readable.

Source `icelight/workers/event-ingest/src/handler.ts:178`

```ts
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
  } catch (err) {
```

## Understand what the warehouse does

Imagine a bookshelf. Object storage holds files. A table snapshot lists which data belongs in one readable version through its metadata. The catalog tells a reader where to start for a named table. The SQL service reads that table to answer a question. The application queries a table name instead of choosing whichever uploaded file looks newest.

```mermaid
flowchart LR
 A[Pipeline delivery] --> B[Configured Iceberg sink]
 B --> C[Commit table version]
 C --> D[Catalog resolves table]
 D --> E[Basin SQL reads committed rows]
 E --> F[Events measure]
```

**Check the handoff.** At the input to the pipeline, `properties` is still an object. The local test reads `properties.orderId` and expects `o19`. See `icelight/packages/core/src/validation.ts` at line 138. At the other end the query schema maps `messageId` to `message_id` and models nested properties as text. Verify the physical table type, the returned value and the extraction of order ID and numeric revenue on the same test record. The in-memory pipeline cannot prove how the sink encodes it. A human can read the JSON. A measure needs to extract a particular field with a type. The database timestamp for ingestion and the user action timestamp serve different purposes. Use action time for the question “When did someone start?” Use receipt and ingestion times to investigate delivery lag. A device clock can be wrong.

Source `icelight/workers/query-api/src/query/schema/events.ts:20`

```ts
export const events = analytics.table('events', {
  // Pipeline-added timestamp
  __ingest_ts: timestamp('__ingest_ts', { mode: 'date' }),

  // Event identification
  messageId: text('message_id').notNull(),
  type: text('type').notNull(), // 'track' | 'identify' | 'page' | 'screen' | 'group' | 'alias'

  // User identification
  userId: text('user_id'),
  anonymousId: text('anonymous_id'),

  // Event data
  event: text('event'), // For track events
  name: text('name'), // For page/screen events
```

Source `icelight/workers/query-api/src/query/schema/events.ts:36`

```ts
  // JSON fields (stored as JSON strings in Iceberg)
  properties: text('properties'), // JSON string
  traits: text('traits'), // JSON string
  context: text('context'), // JSON string

  // Timestamps (stored as microseconds in Iceberg)
  timestamp: timestamp('timestamp', { mode: 'date' }),
  sentAt: timestamp('sent_at', { mode: 'date' }),
  receivedAt: timestamp('received_at', { mode: 'date' }),
```

The default configuration maps `orderId`, `revenue` and `currency`. Our proposed `attemptId` needs its own mapping to become a convenient named dimension. Add an entry like `{ name: 'attemptId', path: '$.attemptId', type: 'string' }` to the properties configuration used by the deployment. Check the resulting metadata for the actual member name. Try a string, an absent field and an older event before making a dashboard depend on it.

Source `icelight/workers/query-api/src/query/cubes/json-config.ts:42`

```ts
export const DEFAULT_CUBE_CONFIG: CubeJsonConfig = {
  properties: [
    // Track event fields (from simulator)
    { name: 'orderId', title: 'Order ID', path: '$.orderId', type: 'string' },
    { name: 'revenue', title: 'Revenue', path: '$.revenue', type: 'number' },
    { name: 'currency', title: 'Currency', path: '$.currency', type: 'string' },
    { name: 'product', title: 'Product', path: '$.product', type: 'string' },
    { name: 'quantity', title: 'Quantity', path: '$.quantity', type: 'number' },
```

## Prove that one event arrived

Use the query service with an authorized operator account in a test environment. First inspect `GET /tables/analytics/events`. Then send the following body to `POST /query`. Replace the message value with the fresh ID from your test. A production customer should not need access to raw SQL.

```json
{"sql":"SELECT message_id, event, received_at FROM analytics.events WHERE message_id = 'lesson-paid-001' LIMIT 2"}
```

Zero rows can mean the sink has not committed yet, the request went to another environment or the event never arrived. Check the warehouse, the pipeline binding and the latest completed write. Retry on a bounded schedule. One matching row with the right event is evidence for this delivery. Two rows prove that the ID is repeated. A total count above zero could be entirely yesterday’s data.

**Exercise.** Imagine the client times out after the server accepted the batch. Save the pending delivery and retry with a stable ID. Keep the raw copies for diagnosis within your retention policy. Build a reporting view that accepts one consistent payload per delivery, flags conflicting versions and counts a paid order once by its business key. Confirm that a second legitimate order for the same user still counts.

[Provisioning walkthrough](../icelight/markdown/11-setup.md) · [Delivery edge cases](../icelight/markdown/08-delivery.md) · [Iceberg commit path](03-iceberg.md)

[Previous lesson](15-queries.md) · [Course map](README.md) · [Next lesson](17-journeys.md)
