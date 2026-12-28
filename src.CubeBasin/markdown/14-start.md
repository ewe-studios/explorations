# 1. Your first answer in four rows

You run a coaching business. Remy says “I brought in twice as much as Nok.” Nok says “We had the same number of bookings.” Can both be right?

Start with the controls in the HTML edition. Leave the organization on `org-a`. Tick **Group by coach**. Predict what will happen when you switch from **Bookings** to **Booked amount**. Switch it, then expand **Show the HTTP request**. You have just changed the question without changing the underlying data. If you are reading Markdown, use the table below. Every exercise also works with a pencil.

## Meet the rows

One row represents one booking. This is its **grain**. A booking is different from an attendance, a payment or a visit to the checkout page. Decide which thing you are counting before you write a query.

| Booking | Coach | Booked amount | Date in UTC |
|---|---|---|---|
| 1 | Remy | 500 | October 1, 2026 |
| 2 | Remy | 700 | October 2 |
| 3 | Nok | 300 | October 3 |
| 4 | Nok | 300 | October 10 |

Remy has 500 + 700 = 1,200. Nok has 300 + 300 = 600. Both have two bookings. Total booked value is 1,800. Both coaches were right. If the question is whether Remy worked more hours, we lack booking duration. If it is how much money reached the bank, we lack payment and refund records. The best analysis sometimes ends with a missing column.

The original fixture also has a second organization with one deliberately conspicuous amount. Change to `org-b`. If 9,999 appears in the first organization’s results, stop and investigate access before trusting any chart. The classroom simulator includes only these five demonstration rows. The real migration also generates a larger sample for `remy`.

Source `basin-cube/workers/app/migrations/0001_bookings.sql:12`

```sql
INSERT INTO bookings VALUES
  (1, 'org-a', 'Remy', 500, 1790812800),
  (2, 'org-a', 'Remy', 700, 1790899200),
  (3, 'org-a', 'Nok', 300, 1790985600),
  (4, 'org-a', 'Nok', 300, 1791590400),
  (5, 'org-b', 'Other', 9999, 1790812800);
```

## Learn five words by changing one question

Consider “How much did each coach book in October for my organization?”

| Word | Meaning | What changes when you remove it |
|---|---|---|
| Measure | The calculation, here the sum of amount | Counting instead gives two per coach |
| Dimension | A category, here coach | Removing the grouping gives one total |
| Filter | A rule for which rows qualify | Keeping only Nok drops both Remy rows |
| Time dimension | A date you can restrict or group | Grouping by day reveals the two separate 300 bookings |
| Security context | The authorized scope supplied by the server | Losing the organization restriction can expose another customer |

A **cube** is a named set of these business definitions. The **semantic layer** translates names such as `Bookings.revenue` into database operations. This lets a chart, a support tool and a scheduled report ask for the same calculation. The name is a promise. Read its definition before putting the result on an invoice.

Source `basin-cube/workers/app/src/cubes.ts:6`

```ts
export const bookingsCube = defineCube('Bookings', {
  sql: (ctx) => ({ from: bookings, where: eq(bookings.orgId, ctx.securityContext.orgId as string) }),
  measures: {
    count: { name: 'count', type: 'count', sql: bookings.id },
    revenue: { name: 'revenue', type: 'sum', sql: bookings.amount },
  },
```

The row restriction compares organization IDs. The count uses booking IDs. The sum uses amounts. There is no payment status test. Label this card **Booked value**. There is no currency column either. A product that accepts several currencies must split totals by currency or define a conversion policy first.

Source `basin-cube/workers/app/src/cubes.ts:12`

```ts
  dimensions: {
    id: { name: 'id', type: 'number', sql: bookings.id, primaryKey: true },
    coach: { name: 'coach', type: 'string', sql: bookings.coach },
    bookedAt: { name: 'bookedAt', type: 'time', sql: bookings.bookedAt },
  },
})
```

```mermaid
flowchart LR
 A[Authorized booking rows] --> B[Keep chosen dates and coaches]
 B --> C[Group by coach]
 C --> D[Sum each group]
 D --> E[Display two bars]
```

## Where CubeBasin fits

CubeBasin is the name of this collection and the system we are learning to assemble. You can ship a useful booking dashboard with just the first path. Add the second when you need to ask about behavior that never produced a booking.

```mermaid
flowchart TD
 A[Booking application] --> B[D1 bookings table]
 B --> C[Bookings cube]
 C --> D[Live dashboard card]
 E[Product interactions] --> F[Ingest Worker and Pipeline]
 F --> G[Iceberg events table]
 G --> H[Basin SQL and Events cube]
 H --> I[Historical dashboard card]
```

A Worker is application code that receives a request. D1 holds the operational rows in this example. A Pipeline carries batches of events. Iceberg describes a table through metadata and data files. A snapshot identifies one committed version of that table. Basin SQL reads the historical table. Drizzle describes columns and builds database operations. Drizzle Cube lets callers ask questions using business names. None of those pieces can infer what your business means by a completed sale.

Look at the application’s registration. Only the booking cube is present. The demonstration accepts the caller’s choice of organization. This is why the classroom switch is so convenient and why copying it into a public service would be dangerous.

Source `basin-cube/workers/app/src/app.ts:7`

```ts
export const ORG_HEADER = 'x-organisation-id'
export const DEFAULT_ORG = 'remy'

export function createApp(d1: AnyD1Database) {
  return createCubeApp({
    cubes: [bookingsCube], drizzle: drizzle(d1, { schema }) as any, schema, engineType: 'sqlite',
    // Demo only: any caller can pick a tenant with this header. Not safe in public.
    extractSecurityContext: async (c) => ({ orgId: c.req.header(ORG_HEADER) ?? DEFAULT_ORG }),
  })
```

## Choose the smallest system that answers your question

| Question | Start with | What you must add |
|---|---|---|
| Who booked today? | Bookings grouped by coach | A defined business day and time zone |
| How many people left checkout? | A sequence of Events | Stable identities, a completion window and a way to exclude incomplete observation |
| Did our new onboarding help? | Events grouped by assigned variant | A recorded assignment and exposure, plus a comparison design |
| How much can we invoice? | A verified usage or payment ledger | Reversals, deduplication, currency and reconciliation |
| Can a customer explore their own data? | Scoped measures and a query builder | Authentication, permissions, query limits and safe exports |
| Can an assistant answer questions? | The tool interface over approved cubes | The same access checks and an explanation of the query it ran |

**Try it.** Keep only Nok and turn grouping off. Predict the amount, count and average. The answers are 600, 2 and 300. Now remove the filter. The average becomes 450. If a coach had no bookings, the average for that coach would be undefined. A zero amount would make a different claim. Keep that distinction when you build the first dashboard.

[Inspect the fixture checks](../basin-cube/markdown/04-fixtures.md) · [See the architecture](01-architecture.md)

[Course map](README.md) · [Next lesson](15-queries.md)
