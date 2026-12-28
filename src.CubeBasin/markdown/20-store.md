# Storefront 1. Did we sell more T-shirts or mugs?

Imagine opening a shop called North. You sell ocean-blue T-shirts and two designs of coffee mug. On Monday morning the warehouse says mugs won. The sales lead says T-shirts won. Your first job as the owner is to decide what to reorder with limited cash.

By the end of this lesson you will be able to defend both answers, explain why neither is enough to place a purchase order, and run the same questions through four working example cubes. No previous knowledge of databases is required.

## Read five receipts before building a dashboard

All amounts are in US dollars. Prices exclude tax and shipping. The report closes at the start of March 1, 2026 UTC. Each receipt represents one paid order. Assume the shop opened on January 1 so that the first purchase we see really is the first purchase.

| Order | Date | Buyer | Contents | Paid | Later refund |
|---|---|---|---|---|---|
| A | Jan 1 | Ada | Two medium shirts at $25 each, $5 off the pair, and a $15 sun mug | $60 | $0 |
| B | Jan 5 | Ben | One sun mug | $15 | $15 |
| C | Jan 10 | Chi | One large shirt | $25 | $0 |
| D | Jan 20 | Ada | One moon mug | $15 | $0 |
| E | Feb 25 | Dev | One sun mug | $15 | $0 |

**Try it before reading on.** Count customers, orders, lines and individual products. Which count would you use to buy shipping labels? Which one would you use to replenish stock?

There are four customers, five paid orders, six lines and seven units. Ada bought twice. Her first receipt has two lines because the two identical shirts share one line with quantity two. One label per order works only if each order ships as one parcel. For split shipments you need a parcel table. For replenishment you need quantities by exact stock item and the count of returns fit to resell.

| Business question | Calculation | Answer |
|---|---|---|
| What was the list value of the items sold? | 3 shirts × $25 + 4 mugs × $15 | $135 |
| How much merchandise value did we charge? | $135 − $5 discount | $130 |
| What remains after merchandise refunds? | $130 − $15 | $115 |
| What was average paid order value? | $130 / 5 | $26 |
| What remains per originally paid order? | $115 / 5 | $23 |
| How many buyers placed a second order by the cutoff? | Ada among four buyers | 1 of 4 |

We retain Ben’s order in the paid-order denominator because payment happened. Removing it after the refund would hide the experience that caused the loss. The last row is a snapshot of observed buyers. The [retention lesson](22-loyalty.md) gives every buyer the same opportunity to return and gets a different percentage.

## Decide who needs which answer

The warehouse sees four mugs against three shirts. Sales sees $70 remaining on shirts against $45 on mugs. Customer success sees a broken mug and a fit problem. Finance still needs the cost of goods, packaging, fees and refunds paid out by period. A product lead wants to know whether unavailable sizes kept people from ordering. A receipt cannot tell you what a shopper tried to buy and never received.

```mermaid
flowchart LR
 A[Storefront] --> B[Observed actions]
 A --> C[Paid orders and lines]
 A --> D[Delivery and support]
 B --> E[Checkout friction]
 C --> F[Units and net sales]
 D --> G[Problems after delivery]
 C --> H[Repeat purchase]
```

For the next reorder, inspect the stock keeping unit, or **SKU**. A SKU identifies a specific sellable variant. Two medium ocean shirts and one large ocean shirt sold. If large was unavailable for most of the month, the sales ranking hides unmet demand. Record time available, product views that offered each size and denied selections. Compare paid units per available day and blocked shoppers per interested shopper. Do not infer that every blocked shopper would have purchased.

To decide whether to advertise mugs, extend the arithmetic. Suppose each shipped mug costs $6 and packaging costs $2 per mug. Four dispatched mugs would consume $32. Against $45 after refunds that leaves $13 before payment fees, advertising, support and other costs. These are hypothetical costs. The fixture does not contain dispatch or cost evidence. Store the actual cost at fulfillment so a later supplier price change cannot rewrite January.

## Choose the unit of analysis for each product

The **grain** of a table is what one row represents. Decide this before attaching prices or counting people. A download, a shipment and a renewal have different definitions of success.

| Product | Keep one row per | What success looks like | What might block it | Useful return measure |
|---|---|---|---|---|
| Apparel | Order line with SKU, size and color | Delivered and kept past the return window | Missing size, confusing fit guide | Next paid order and size exchange rate |
| Ceramic mugs | Line and separate parcel contents | Intact delivery | Damage, shipping cost, late arrival | Repeat gift order or purchase of another design |
| Shirt and mug bundle | Priced parent plus component allocations | All components fulfilled | One unavailable component | Later standalone component order |
| Personalized print | Job or proof revision | Approved artwork and shipment on time | Upload error or approval delay | Another paid print job |
| Digital pattern | Purchased entitlement | First successful access | Broken link or incompatible format | Second project or later purchase |
| Coffee subscription | Contract and billing cycle | Paid renewal and fulfilled shipment | Failed payment, pause or cancellation | Eligible cycles renewed after the retry period |
| API subscription | Account, invoice and billable usage change | First successful integration | Authentication or quota failure | Accounts still doing meaningful work in week four |

For a $32 bundle of a $25 shirt and $15 mug, one defensible merchandising policy allocates $20 to the shirt and $12 to the mug in proportion to list value. Keep the $32 parent for the receipt. Use the allocations alone for category sales. Summing parent and components produces $64 from a $32 order. Decide how to allocate a partial refund and any rounding cent before comparing categories. A free replacement consumes stock and support effort without creating a second sale.

## Run the shop without a cloud account

From the root of the explorations repository use Node.js 26. The first command after changing directory uses only built-in SQLite and the files in this guide. It creates an in-memory shop, runs the reports, checks every expected value and exits. It needs no customer data.

```sh
cd src.CubeBasin
node shop/run.mjs
```

Read the reports in order. The sales output uses **cents**. A value of 7000 means $70. The second store, South, reuses order A and has a single line worth 99999 cents. Its distinctive value makes a missing store restriction visible. The remaining outputs are the worked examples for the next two chapters.

The shop has four files you can inspect. [The fixture](../shop/fixture.sql) creates the operational tables and sales view. [The reports](../shop/reports.sql) reduce journeys, support cases and repeat purchases to one row per decision. [The cube definitions](../shop/cubes.ts) expose those rows to Drizzle Cube. [The runner](../shop/run.mjs) states the expected answers.

## Go from a receipt to a named measure

CubeBasin combines pieces from separate projects. The booking Worker shows how the server limits rows to an organization and exposes a sum. The shop uses that same model with its own schema. These retail cubes are included in this tutorial. The original booking and event Workers do not automatically serve them.

Source `basin-cube/workers/app/src/cubes.ts:6`

```ts
export const bookingsCube = defineCube('Bookings', {
  sql: (ctx) => ({ from: bookings, where: eq(bookings.orgId, ctx.securityContext.orgId as string) }),
  measures: {
    count: { name: 'count', type: 'count', sql: bookings.id },
    revenue: { name: 'revenue', type: 'sum', sql: bookings.amount },
  },
```

Source `basin-cube/workers/app/src/app.ts:10`

```ts
export function createApp(d1: AnyD1Database) {
  return createCubeApp({
    cubes: [bookingsCube], drizzle: drizzle(d1, { schema }) as any, schema, engineType: 'sqlite',
    // Demo only: any caller can pick a tenant with this header. Not safe in public.
    extractSecurityContext: async (c) => ({ orgId: c.req.header(ORG_HEADER) ?? DEFAULT_ORG }),
  })
```

Ben received $5 and then $10 on the same mug. Joining the line directly to both credit records would repeat its $15 price. The example first sums credits per store and line, then joins that single result. The left join preserves lines without refunds. The discount on A1 is $5 for the whole line. Subtract it once.

Example `shop/fixture.sql:35`

```sql
INSERT INTO credits VALUES
 ('north','r1','B1',500,'2026-01-09'), ('north','r2','B1',1000,'2026-01-11');

CREATE VIEW sales_lines AS
WITH refunds AS (
  SELECT store,line_id,sum(cents) AS refunded FROM credits
  WHERE posted < '2026-03-01' GROUP BY store,line_id
)
SELECT l.*, o.customer, o.paid, o.delivered, coalesce(r.refunded,0) AS refund_cents,
       qty*unit_cents-discount_cents-coalesce(r.refunded,0) AS net_cents
FROM lines l JOIN orders o USING(store,order_id)
LEFT JOIN refunds r USING(store,line_id)
WHERE o.paid < '2026-03-01';
```

```mermaid
flowchart TD
 A[Two credits for B1] --> B[Sum by store and line]
 B --> C[One refund amount for B1]
 D[Order lines with quantities] --> E[Join at line grain]
 C --> E
 E --> F[Net cents per line]
 F --> G[Sum by category or SKU]
```

A **measure** is a named calculation. A **dimension** is a way to split the result. The example sums quantities and net cents, but counts distinct order IDs. The server supplies one store before aggregation.

Example `shop/cubes.ts:36`

```ts
const salesCube = defineCube('Sales', {
  sql: ctx => ({ from: sales, where: eq(sales.store, ctx.securityContext.store as string) }),
  measures: {
    units: { name: 'units', type: 'sum', sql: sales.qty },
    orders: { name: 'orders', type: 'countDistinct', sql: sales.orderId },
    netCents: { name: 'netCents', type: 'sum', sql: sales.net },
  },
  dimensions: {
    category: { name: 'category', type: 'string', sql: sales.category },
    sku: { name: 'sku', type: 'string', sql: sales.sku },
  },
})
```

Send the following body to `POST /cubejs-api/v1/load` on the example shop handler. The optional contract command below sends it in memory, so no HTTP server is required.

```json
{
  "query": {
    "measures": [
      "Sales.orders",
      "Sales.units",
      "Sales.netCents"
    ],
    "dimensions": [
      "Sales.category"
    ],
    "order": {
      "Sales.category": "asc"
    }
  }
}
```

Expect four mug orders, four mug units and 4500 cents. Expect two shirt orders, three shirt units and 7000 cents. The order counts add up to six because A contains both products. To obtain the store total, request the measures again without grouping.

```json
{
  "query": {
    "measures": [
      "Sales.orders",
      "Sales.units",
      "Sales.netCents"
    ]
  }
}
```

The result is five orders, seven units and 11500 cents. To decide between sun and moon designs, replace the category dimension and order key with `Sales.sku`. Sun sold three units with $30 remaining. Moon sold one with $15 remaining. Try tracing the two credits back to the sun mug.

## Verify the API implementation

With trusted copies of the original repositories and npm access, run the following from `src.CubeBasin`. Adjust the source parent for your machine. This downloads dependencies into temporary storage, uses the real Drizzle Cube adapter with a local SQLite stand-in for D1, and runs the requests printed across these chapters. It also tests the original examples.

```sh
node contracts.mjs /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin
```

The shop test host chooses North or South in server code. Production needs verified membership and authorization before setting the security context. Never use a customer-selected store ID as proof of access.

Finally, the event cube has a measure named purchases. It counts matching event rows. Two deliveries of the same purchase can count twice. The shop uses paid orders as its commercial record and events to investigate the path to that outcome.

Source `icelight/workers/query-api/src/query/cubes/events.ts:141`

```ts
      purchases: {
        name: 'purchases',
        title: 'Purchases',
        description: 'Number of "Purchase Completed" track events',
        synonyms: ['orders', 'sales', 'conversions'],
        type: 'count',
        sql: events.messageId as any,
        filters: [() => eq(events.event, 'Purchase Completed') as any],
      },
```

[Next — Where do shoppers get stuck?](21-friction.md) · [Course map](README.md)
