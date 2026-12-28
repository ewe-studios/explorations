# Storefront 2. Where do shoppers get stuck?

Ada tried to pay at 09:47. Her payment was declined. At 10:00 the shop received payment for order A. A dashboard that counts declines as lost orders would tell you to recover a sale you already made. A dashboard that looks only at paid orders would hide a problem Ada had to overcome.

Start with a question the product team can act on. **Of the checkouts started, how many paid within an hour, how many recovered after a known block, and how many remain unexplained?** Then work backward to the evidence.

## Draw the journey and its possible exits

A funnel is the sequence you expect shoppers to follow. Real customers loop, leave and come back. Keep both the intended path and the detours.

```mermaid
flowchart LR
 A[View shirt] --> B[Choose size]
 B --> C{In stock?}
 C -->|No| D[Waitlist or choose another size]
 D --> B
 C -->|Yes| E[Add to cart]
 E --> F[Start checkout]
 F --> G[View shipping quote]
 G --> H[Attempt payment]
 H --> I{Accepted?}
 I -->|No| J[Try another method]
 J --> H
 I -->|Yes| K[Verified paid order]
```

A shopper who never gets past size selection is invisible to a checkout-only report. Keep an earlier product funnel too. A useful rule might count distinct shopping sessions that view a product, select a variant, add it to a basket and begin checkout in order. Keep the product ID through those steps. Viewing a mug and adding a shirt should not count as a successful mug journey.

| Signal | Authoritative trigger | Minimum evidence | Decision |
|---|---|---|---|
| Product Viewed | Product detail actually visible | View ID, session, product, channel | Which product pages attract qualified interest? |
| Variant Unavailable | Inventory service rejects the chosen variant | Selection ID, SKU, reason, availability time | Reorder size L or change the selector? |
| Cart Item Added | Basket service commits the line | Cart ID, line ID, SKU, quantity change | Does selection translate into a basket? |
| Checkout Started | Server persists a new attempt | Attempt ID, cart ID, currency | Which baskets reach a payable state? |
| Shipping Quote Shown | Shopper sees a valid quote | Attempt ID, shipping band, delivery estimate | Test displaying a quote earlier |
| Payment Blocked | Payment integration returns a classified failure | Attempt ID, payment attempt ID, safe reason | Fix provider errors or improve recovery |
| Purchase Completed | Backend records a verified paid transition | Order ID, attempt ID, currency, amount | Reconcile the operational order to the event |

These are proposed product events. Keep the reason vocabulary small. Separate stock, region restrictions, address validation, authentication and provider outages. Record an explicit unknown when the producer cannot classify the reason. Never send payment credentials, raw gateway error bodies, addresses or support transcripts in analytics properties. Use opaque identifiers and restrict access to any identity mapping.

## Instrument one attempt

This synthetic batch compresses Ada’s 15-minute journey into one request. In the product each producer records its event at the time it happens. The server should save the paid transition and a pending delivery together so a crash between the database write and the network call does not silently erase the sale. A publisher can then retry that delivery with the same message ID.

```json
{
  "batch": [
    {
      "type": "track",
      "event": "Checkout Started",
      "messageId": "north-a-1",
      "userId": "buyer-01",
      "timestamp": "2026-01-01T09:45:00Z",
      "properties": {
        "attemptId": "a"
      }
    },
    {
      "type": "track",
      "event": "Payment Blocked",
      "messageId": "north-a-2",
      "userId": "buyer-01",
      "timestamp": "2026-01-01T09:47:00Z",
      "properties": {
        "attemptId": "a",
        "reason": "declined"
      }
    },
    {
      "type": "track",
      "event": "Purchase Completed",
      "messageId": "north-a-3",
      "userId": "buyer-01",
      "timestamp": "2026-01-01T10:00:00Z",
      "properties": {
        "attemptId": "a",
        "orderId": "A",
        "currency": "USD",
        "revenue": 60
      }
    }
  ]
}
```

The local contract sends this body to `POST /v1/batch` on the Icelight ingest handler. Inspect three different message IDs, one attempt ID and one order ID. Keeping them separate allows the same checkout to contain several real payment attempts. For a multi-item order, emit order revenue once. Use separate line facts for the shirt and mug. Sending $60 on each line would manufacture $120.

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
```

Notice the generated message ID fallback. When a producer retries without a stable ID, it can create two apparently distinct deliveries. Notice also the event time fallback to receipt time. Offline devices may report late. Record whether the producer supplied a trustworthy time if sequence matters. Persist a source sequence for events sharing a timestamp. At ingestion use verified store scope from the trusted producer or isolate stores by deployment. The example batch assumes an isolated North stream.

## Connect Icelight, Basin and Iceberg

The software has two jobs. Capture what happened and give the team a reliable way to ask about it later. The first part already has a Worker and a pipeline binding. Turning delivery records into a checkout outcome tied to the order system is application work.

```mermaid
flowchart TD
 A[Product and backend tracking] --> B[Icelight ingest Worker]
 B --> C[Pipeline and Iceberg sink]
 C --> D[Committed analytics events]
 D --> E[Basin SQL]
 E --> F[Events cube for exploration]
 E --> G[Proposed attempt preparation job]
 H[Verified paid orders] --> G
 G --> I[One row per scoped attempt]
 I --> J[Checkout cube]
```

1. Send the batch using the [ingest walkthrough](16-collect.md). A successful send confirms the handoff. It says nothing about how many orders were paid.
2. Wait for visibility in the intended table. Inspect the three message IDs and compare their event times and receipt times. Check the actual stored representation of properties before extracting attempt ID.
3. Query the Events cube for descriptive activity. Grouping by event shows the decline and the purchase. Two group counts alone cannot connect them to one attempt.
4. In a proposed preparation job, deduplicate identical deliveries by trusted store and message ID. Quarantine conflicting versions. Link the attempt to a verified order using store and attempt identity. Require a unique paid-order attribution or investigate the conflict. Write one outcome row per attempt for the report.
5. Publish the latest complete observation time. If the event pipeline is an hour behind the order service, wait for the slower source before labeling a checkout lost.

Source `icelight/workers/query-api/src/query/schema/events.ts:24`

```ts
  // Event identification
  messageId: text('message_id').notNull(),
  type: text('type').notNull(), // 'track' | 'identify' | 'page' | 'screen' | 'group' | 'alias'

  // User identification
  userId: text('user_id'),
  anonymousId: text('anonymous_id'),

  // Event data
  event: text('event'), // For track events
  name: text('name'), // For page/screen events

  // JSON fields (stored as JSON strings in Iceberg)
  properties: text('properties'), // JSON string
  traits: text('traits'), // JSON string
  context: text('context'), // JSON string
```

The query schema exposes event names, user identities and JSON properties. Its default property list includes several retail fields. Add mappings for the custom attempt and reason fields if you want to explore them by name. Confirm their actual exposed names through metadata. Merely placing a value in JSON cannot create a cross-store join.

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

Source `icelight/workers/query-api/src/query/cubes/events.ts:116`

```ts
      // === Dynamic JSON Dimensions from Config ===
      ...propertiesDimensions,
      ...traitsDimensions,
      ...contextDimensions,
    } as any,
```

For an operator’s first check, send this bounded statement through the historical query service using its `POST /query` body field `sql`. Use only a private test table with the synthetic data. Check whether each ID occurs exactly once and whether the order ID appears on the paid event. A repeated ID is evidence about delivery, not another shopper.

```sql
SELECT message_id, event, timestamp, properties
FROM analytics.events
WHERE message_id IN ('north-a-1','north-a-2','north-a-3')
ORDER BY timestamp
LIMIT 10
```

## Give every checkout exactly one outcome

The local lab starts from prepared attempts, recorded blocks and paid orders in SQLite. It lets you test the business rule without a remote catalog. It does not move data from Iceberg to D1. The sample query client uses a Postgres-style adapter for Basin SQL. Translate and test the SQLite date functions on the target engine before running this logic there.

The observation period begins at the recorded start and ends just before the one-hour mark. At exactly one hour a payment is late for this metric. A valid paid order can still contribute to sales. An immature attempt is pending even if it already shows signs of progress. That gives each eligible attempt the same observation period.

Example `shop/reports.sql:2`

```sql
CREATE VIEW checkout AS
SELECT a.store,a.attempt,
 CASE WHEN datetime(a.started,'+1 hour') > '2026-03-01 00:00:00' THEN 'pending'
      WHEN o.paid >= a.started AND datetime(o.paid) < datetime(a.started,'+1 hour')
        THEN CASE WHEN count(b.reason)>0 THEN 'recovered' ELSE 'paid' END
      WHEN count(b.reason)>0 THEN 'blocked'
      ELSE 'unexplained' END AS outcome
FROM attempts a LEFT JOIN orders o USING(store,order_id)
LEFT JOIN blocks b ON b.store=a.store AND b.attempt=a.attempt
 AND b.occurred>=a.started AND datetime(b.occurred)<datetime(a.started,'+1 hour')
 AND (o.paid IS NULL OR b.occurred<o.paid)
GROUP BY a.store,a.attempt;
```

| Attempt | Evidence | Outcome |
|---|---|---|
| a | Declined and then paid within 15 minutes | Recovered |
| b, c, d, e | Paid within the window with no recorded block | Paid |
| f | Two stock failures on the same attempt and no purchase | Blocked |
| g | No purchase and no recorded failure | Unexplained |
| h | Started at 23:45 on February 28, only 15 minutes observed | Pending |

Use this request with the shop handler. The cube counts the rows of the prepared view. Its result is small enough to audit against the table.

```json
{
  "query": {
    "measures": [
      "Checkout.attempts"
    ],
    "dimensions": [
      "Checkout.outcome"
    ],
    "order": {
      "Checkout.outcome": "asc"
    }
  }
}
```

Example `shop/cubes.ts:48`

```ts
const checkoutCube = defineCube('Checkout', {
  sql: ctx => ({ from: checkout, where: eq(checkout.store, ctx.securityContext.store as string) }),
  measures: { attempts: { name: 'attempts', type: 'count', sql: checkout.attempt } },
  dimensions: { outcome: { name: 'outcome', type: 'string', sql: checkout.outcome } },
})
```

Eight starts minus one pending leaves seven eligible attempts. Four paid directly and one recovered. That makes **5/7, or 71.4 percent**, completed within one hour. Two eligible attempts encountered a known block, a and f. One of those two recovered. The recovery rate is 50 percent. There are three block records but only two affected checkouts. The absence of a recorded problem on g cannot distinguish a distracted shopper from a broken tracking script.

## Decide whether a change worked

Suppose shoppers leave after seeing the shipping quote. An expensive quote, a late estimated delivery and an unrelated mobile rendering problem can all produce that pattern. First inspect whether the quote was successfully displayed, whether the payment control was usable and whether failures concentrate in a browser or shipping region. Compare rates among eligible checkouts in each group. A busy region will naturally contribute more failures in absolute terms.

Try a controlled experiment showing shipping estimates on the basket page. Assign the experience before the shopper sees the new information. Keep a shopper in the same variant. Record assignment and actual exposure separately. Use paid orders per eligible assigned basket as the primary measure. Measuring only people who still proceed to checkout can make the change look successful by removing price-sensitive shoppers from the denominator.

For example, 100 eligible baskets in the original experience produce 80 checkouts and 40 payments. The alternative produces 50 checkouts and 35 payments from 100 baskets. Checkout completion rises from 50 to 70 percent while basket conversion falls from 40 to 35 percent. The business has fewer paid orders. Check net contribution, quote errors, customer contacts and refunds over mature windows before deciding. These invented counts illustrate the risk. They do not establish an experimental result.

[Previous — Sales](20-store.md) · [Next — Customer success and retention](22-loyalty.md) · [Ordered funnels and flows](17-journeys.md)
