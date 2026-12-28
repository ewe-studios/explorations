# Storefront 3. Did customers get what they came for?

A paid order is the beginning of a customer relationship. Ben paid $15 for a sun mug. It arrived broken. Support issued two partial refunds and closed the case. Sales should keep the original paid order, reverse the $15 in its adjusted total, and let operations investigate packaging. Customer success should check that Ben received the resolution he wanted. A closed case alone cannot establish that.

## Define success for the customer

Start with a promise that can be checked. A shirt should arrive in the right size. A mug should arrive intact. A personalized gift must also arrive before its occasion. A software subscription might need a first successful import. Keep an explicit unknown when the evidence ends before the promise can be assessed.

| Stage | Evidence to collect | Metric and denominator | Who acts |
|---|---|---|---|
| Fulfillment | Promised date, carrier scans, completion by parcel | Complete deliveries on time / orders whose promised date has passed | Operations |
| Product quality | Damaged line, SKU, packaging version, shipment | Affected units / delivered units with a full reporting window | Warehouse |
| Support | Case ID, reason, first human reply and resolution events | Time to first response, with unanswered cases separately visible | Customer success |
| Recovery | Replacement delivery or posted credit and customer confirmation | Confirmed resolutions / eligible cases, plus unknowns | Support lead |
| Loyalty | Verified customer key and later paid order | Repeat buyers / first buyers with full observation | Growth |

A ticket can indicate a product issue, an information gap or a proactive question. A customer with no ticket may still be unhappy. Pair the contact rate with return and exchange outcomes, delivery evidence and appropriately collected feedback. Report the response rate alongside satisfaction. Five happy replies from 100 invitations cannot describe the other 95 customers.

## Count affected orders separately from workload

Our first working support report asks how many delivered orders attracted a case during the first seven calendar days, starting on the UTC delivery date. The window includes delivery day through day six. It excludes day seven. The shop uses one delivery date per order. For split shipments, choose a line or parcel delivery date for damage and the final delivery date for complete-order promises.

| Order | Delivered | Cases opened in the window | Open at March 1 |
|---|---|---|---|
| A | January 4 | None | No |
| B | January 8 | One broken mug report | No |
| C | January 13 | Two fit reports | Yes, one remains open |
| D | January 24 | None | No |
| E | No confirmed delivery | Not eligible | Unknown |

A left join keeps quiet orders A and D in the denominator. The date restriction on the case belongs in the join condition. Moving it into a final filter could discard orders that have no case. Group by order before counting affected orders. The sample assumes each case refers to a single line. A real case covering multiple items needs an explicit mapping and distinct case counts.

Example `shop/reports.sql:15`

```sql
CREATE VIEW success AS
SELECT o.store,o.order_id,count(c.case_id) AS tickets,
       count(c.case_id)>0 AS affected,
       max(c.case_id IS NOT NULL AND (c.resolved IS NULL OR c.resolved>='2026-03-01')) AS open_issue
FROM orders o LEFT JOIN lines l USING(store,order_id)
LEFT JOIN cases c ON c.store=l.store AND c.line_id=l.line_id
 AND c.opened>=o.delivered AND c.opened<date(o.delivered,'+7 days')
WHERE date(o.delivered,'+7 days') <= '2026-03-01'
GROUP BY o.store,o.order_id;
```

The view gives each order a ticket count, an affected flag and an open-issue flag. These are different quantities. Two reports on C require two pieces of work and identify one affected order.

```json
{
  "query": {
    "measures": [
      "Delivery.orders",
      "Delivery.tickets",
      "Delivery.affected",
      "Delivery.unresolved"
    ]
  }
}
```

The handler returns four eligible orders, three tickets, two affected orders and one order with a still-open issue. That gives **50 percent of eligible orders with contact** and **75 tickets per 100 eligible orders**. The second figure is workload intensity. It can exceed 100. The unresolved measure counts orders with an open case from the initial window as of the report cutoff. It is not a count of all open tickets in the company.

```mermaid
flowchart TD
 A[Five paid orders] --> B[Four fully observed deliveries]
 A --> C[One awaiting evidence]
 B --> D[Two with contact]
 B --> E[Two without contact]
 D --> F[B resolved]
 D --> G[C has an open issue]
```

Use an authorized case-management screen to investigate C. Check whether the size guide matched the variant and whether the follow-up concerned the same exchange. For B, compare damaged sun mugs across packaging versions and carriers using delivered units as the denominator. One damaged mug in a tiny shop justifies investigation. It provides little evidence about an entire supplier.

## Who came back within 30 days?

A **cohort** is a group of customers who entered under the same rule in a given period. For a January acquisition cohort, find each customer’s first paid order across all available history, then select first purchases in January. Filtering the order history to January first can turn an existing December customer into a supposed new customer.

This shop uses one stable buyer per store, the first paid timestamp, and a later paid order strictly before 30 days have elapsed. The customer must have had all 30 days to qualify for the rate. In a system where two payments can share a timestamp, tie-break by a durable order sequence and state whether simultaneous orders count. The synthetic fixture has distinct purchase times per customer.

Example `shop/reports.sql:25`

```sql
CREATE VIEW repeat_buyers AS
WITH first_paid AS (
  SELECT store,customer,min(paid) AS origin FROM orders
  WHERE paid<'2026-03-01' GROUP BY store,customer
)
SELECT f.store,f.customer,f.origin,
 CASE WHEN datetime(f.origin,'+30 days') > '2026-03-01 00:00:00' THEN 'pending'
      WHEN EXISTS (SELECT 1 FROM orders o
       WHERE o.store=f.store AND o.customer=f.customer AND o.paid>f.origin
       AND datetime(o.paid)<datetime(f.origin,'+30 days')) THEN 'repeat'
      ELSE 'single' END AS outcome
FROM first_paid f;
```

```mermaid
flowchart LR
 A[Four first buyers] --> B{Full 30 days observed?}
 B -->|No| C[Dev pending]
 B -->|Yes| D{Another paid order in window?}
 D -->|Yes| E[Ada]
 D -->|No| F[Ben and Chi]
```

```json
{
  "query": {
    "measures": [
      "Repeat.buyers"
    ],
    "dimensions": [
      "Repeat.outcome"
    ],
    "order": {
      "Repeat.outcome": "asc"
    }
  }
}
```

Ada returned after 19 days to buy a moon mug. Ben and Chi did not place a second paid order within their windows. Dev bought on February 25. Counting Dev as a failure on March 1 would give 1/4 or 25 percent. The mature cohort result is **1/3 or 33.3 percent**, with one buyer pending. Ben remains eligible despite the full refund. Excluding disappointed buyers after the fact would make the retention report look better precisely when the experience deteriorated.

This is a paid-order measure. If the question is whether customers kept a second purchase, require an additional return window and define the treatment of partial refunds and exchanges. If the customer bought a replacement after breakage, distinguish paid repeat demand from a free reshipment. If a guest later registers, use an authorized account linkage. An anonymous browser identifier can span several shoppers, and one person can use several devices.

Source `icelight/workers/query-api/src/query/cubes/events.ts:129`

```ts
      uniqueUsers: {
        name: 'uniqueUsers',
        title: 'Unique Users',
        type: 'countDistinct',
        sql: events.userId as any,
      },
      uniqueAnonymous: {
        name: 'uniqueAnonymous',
        title: 'Unique Anonymous',
        type: 'countDistinct',
        sql: events.anonymousId as any,
      },
```

## Choose a retention question before a chart

The local Drizzle Cube library supports retention configurations with a time dimension, a binding key that identifies the returning entity, entry and activity filters, and periods. The sample Worker releases differ. The retail exercise uses its own SQL window and the simpler `Repeat` cube so its denominator is explicit.

Source `drizzle-cube/src/server/types/retention.ts:58`

```ts
  bindingKey: string | RetentionBindingKeyMapping[]

  /**
   * Date range for cohort analysis (REQUIRED).
   * Users who first performed the cohort action within this range are included.
   */
  dateRange: RetentionDateRange

  /**
   * Granularity for viewing retention periods.
   * Determines how period_number is calculated (day/week/month).
   */
  granularity: 'day' | 'week' | 'month'
```

Source `drizzle-cube/src/server/types/retention.ts:78`

```ts
  /**
   * Retention type:
   * - 'classic': User returned exactly in period N (bounded)
   * - 'rolling': User returned in period N or any later period (unbounded)
   */
  retentionType: 'classic' | 'rolling'

  /**
   * Optional filters on cohort entry events.
   * Applied when identifying which users enter the cohort.
   */
  cohortFilters?: Filter | Filter[]

  /**
   * Optional filters on return activity events.
   * Applied when checking for user activity in each period.
   */
  activityFilters?: Filter | Filter[]
```

| Question | Definition | Practical decision |
|---|---|---|
| Did the buyer place another order soon? | Any later payment before the 30-day boundary | Try a useful complementary product |
| Was the buyer active in week four? | Qualifying activity in that specific period | Investigate the point of disengagement |
| Did the account return in week four or later? | Qualifying activity from that period onward through a common horizon | Assess longer-term reactivation |
| Did the subscription renew? | Successful renewal among contracts due after a defined grace period | Improve renewal reminders or payment recovery |
| Did customers come back for a different category? | A later order in a category absent from the first basket | Evaluate cross-selling |

Ada’s later mug is repeat demand but it is not her first entry into the mug category. The original basket already contained a mug. For category cohorts decide whether mixed baskets enter several groups or a separate mixed group. If a report credits every category touched, never add their customer counts to obtain storewide buyers.

A mug might be bought once a year as a gift. A monthly coffee refill has a different expected rhythm. Compare repeat rates over several windows with cohort sizes visible. A shopper who has no reason to buy a second durable mug in a month is not necessarily a lost customer. For durable goods, successful delivery, low defect rates and verified referrals may answer the more immediate question.

## Put the four cubes to work on Monday

Use one report per grain and show the denominator on every percentage. The shop adapter registers four cubes. The test fixture freezes time, currency and store so every chart can be reproduced. In a deployment carry the store, currency, reporting interval, data coverage and definition version into the request and cache policy. Rebuild dated views or use parameterized queries instead of copying the fixture’s fixed cutoff into production.

Example `shop/cubes.ts:69`

```ts
export function shopApp(d1: AnyD1Database, store: 'north' | 'south') {
  return createCubeApp({
    cubes: [salesCube, checkoutCube, deliveryCube, repeatCube],
    drizzle: drizzle(d1, { schema }) as any, schema, engineType: 'sqlite',
    extractSecurityContext: async () => ({ store }),
  })
}
```

| Owner | Card | Opening result | Next step |
|---|---|---|---|
| Merchandising | Sales by category and SKU | Seven units, $115 after refunds | Compare size availability and net contribution before ordering |
| Product | Checkout outcomes | Five payments from seven mature starts | Inspect stock failures, preserve successful recovery, investigate missing signals |
| Customer success | Delivery follow-up | Two affected orders from four eligible deliveries | Follow up on C and verify resolution on B |
| Growth | First-to-second purchase | One of three eligible buyers returned | Compare mature cohorts after accounting for mixed baskets and gifts |

Do not send a promotional offer solely because a customer appears in the single-purchase group. Suppress outreach when an unresolved complaint or consent restriction applies. Assign the customer success team a service task instead. When testing a follow-up offer, retain an eligible holdout group and compare net contribution per assigned buyer after discounts, fulfillment and refunds. Count every eligible assigned buyer, including people who never opened the message.

## Change the data and predict the result

Run `node shop/run.mjs` from `src.CubeBasin`. For each exercise work in the in-memory database by inserting the statement immediately before `db.close()` in a scratch copy of `shop/run.mjs` in the same directory. Print the matching view again after the change. Try one exercise at a time. The original assertions run before these changes.

```js
db.exec("UPDATE cases SET resolved='2026-02-28' WHERE store='north' AND case_id='t3'")
console.table(db.prepare("SELECT * FROM success WHERE store='north'").all())
```

C still has two tickets and still counts as affected. Its open flag becomes zero. Store sales and buyer retention are unchanged. Now try a second purchase for Ben instead.

```js
db.exec("INSERT INTO orders VALUES ('north','F','Ben','2026-01-27 10:00',NULL)")
db.exec("INSERT INTO lines VALUES ('north','F','F1','mug','moon-12',1,1500,0)")
console.table(db.prepare("SELECT * FROM repeat_buyers WHERE store='north'").all())
```

Ben now qualifies. Two of three mature buyers returned. Net sales rise to $130. The delivery denominator remains four because F has no delivery confirmation. The checkout view also remains unchanged because the exercise created no linked attempt. That last discrepancy is a useful reconciliation alarm. Investigate purchases through other channels and missing instrumentation before declaring that the funnel accounts for the entire business.

[Previous — Checkout friction](21-friction.md) · [Continue with the interactive course](14-start.md) · [Business metric definitions](07-metrics.md)
