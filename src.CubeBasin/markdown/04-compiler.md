# Read a query through the semantic compiler

A cube names a business calculation once. The transport passes a query to the compiler. The compiler still depends on the application to choose the right starting rows.

```mermaid
flowchart TD
    N0["Member names"] --> N1["Mode validation"] --> N2["Cache key"] --> N3["Lookup"]
```


Source `basin-cube/workers/app/src/cubes.ts:6`

```ts
export const bookingsCube = defineCube('Bookings', {
  sql: (ctx) => ({ from: bookings, where: eq(bookings.orgId, ctx.securityContext.orgId as string) }),
  measures: {
    count: { name: 'count', type: 'count', sql: bookings.id },
    revenue: { name: 'revenue', type: 'sum', sql: bookings.amount },
  },
  dimensions: {
```

## Work the example by hand

The D1 migration gives Remy two bookings worth 500 and 700. Nok has two worth 300 each. A fifth row belongs to org-b. The application selects org-a for the following fixture. The equivalent relational operation is to select that organization, group by coach and sum amount.

```http
POST /cubejs-api/v1/load HTTP/1.1
Content-Type: application/json
x-organisation-id: org-a

{"query":{"measures":["Bookings.revenue"],"dimensions":["Bookings.coach"],"order":{"Bookings.coach":"asc"}}}
```

Expect Nok 600 and Remy 1200. The test harness accepts either top-level data or the first result data array. It compares numeric values after conversion. That fallback is suitable for a single question. For a batch, preserve every result and its error.


Source `basin-cube/workers/app/test/checks.ts:31`

```ts
let pass = 0, fail = 0
async function q(label: string, query: unknown, check: (data: any[]) => boolean) {
  const res = await request('/cubejs-api/v1/load', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ query }) })
  const body: any = await res.json().catch(() => ({}))
  // drizzle-cube answers in the multi-result shape: { queryType, results: [{ data }] }
  const rows = body.data ?? body.results?.[0]?.data
  const ok = res.status === 200 && Array.isArray(rows) && check(rows)
```

## Follow the local library revision

The Hono adapter creates a request port. The shared handler receives a function that obtains context from that request. The compiler resolves available cubes. The executor determines the analysis mode, validates it and checks the cache. A regular query on a miss builds a logical plan. The configured optimizer can change it.


Source `drizzle-cube/src/server/executor.ts:548`

```ts
    const { optimisedPlan } = this.buildRegularQueryArtifacts(cubes, query, context)
    const physicalPlan = this.drizzlePlanBuilder.derivePhysicalPlanContext(optimisedPlan)

    // Derive the query the physical builder consumes from the OPTIMISED plan
    // (not the raw user query) so optimiser rewrites take effect in the SQL.
    const planQuery = this.drizzlePlanBuilder.toSemanticQuery(optimisedPlan)
```

The builder derives both physical context and a semantic query from the optimized plan. It passes the built statement and numeric fields to the database executor. It then normalizes time values, fills gaps when requested and prepares annotations. See `drizzle-cube/src/server/executor.ts:555`. A development warning about missing security context cannot enforce a tenant predicate.



```mermaid
flowchart TD
    N0["Logical plan"] --> N1["Optimisation"] --> N2["Physical context"] --> N3["Drizzle query"] --> N4["Rows"]
```

**Key insight.** Suppose a booking worth 500 has three tracking events. A raw join produces three copies of the booking and a sum of 1500. A distinct booking count fixes only the count. Summing distinct amounts would collapse the two legitimate 300 bookings. Aggregate each source to the intended key before joining.

## Check other analysis modes

The executor separates comparison, funnel, flow and retention processing in `drizzle-cube/src/server/executor.ts:279` through line 468. For a funnel, specify an identity, order and completion window. For retention, specify the starting event and qualifying return. For flow, specify the anchor and how repeated steps count. Compare one known user journey with the result before aggregating.

Icelight declares Events.userId and Events.timestamp as the event stream binding and time dimension in `icelight/workers/query-api/src/query/cubes/events.ts:30`. A visitor with only an anonymous identifier lacks that user key. Decide whether to exclude that journey or resolve it through a consented identity map.

## Continue

[Product guide](README.md) · [All repositories](../README.md) · [Next chapter](05-basin-sql.md)
