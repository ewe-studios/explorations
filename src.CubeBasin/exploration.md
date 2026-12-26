---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin
repository: multiple independent repositories
explored_at: 2026-12-26T16:02:59+00:00
---
# CubeBasin

[Product guide](markdown/README.md) · [Repository map](README.md)


A booking service can answer two different questions. How much did we book? How many people reached checkout? The first requires an authoritative booking record. The second requires a sequence of observations.

```mermaid
flowchart TD
    N0["Product action"] --> N1["Booking row in D1"] --> N2["Bookings cube"] --> N3["Live card"]
```

Use [basin-cube](basin-cube/markdown/00-overview.md) to learn the live path. Use [Icelight](icelight/markdown/00-overview.md) to learn the historical path. They share a language for describing questions. Each builds its own application, registers its own cubes and chooses its own execution engine.


Source `basin-cube/workers/app/src/app.ts:10`

```ts
export function createApp(d1: AnyD1Database) {
  return createCubeApp({
    cubes: [bookingsCube], drizzle: drizzle(d1, { schema }) as any, schema, engineType: 'sqlite',
    // Demo only: any caller can pick a tenant with this header. Not safe in public.
    extractSecurityContext: async (c) => ({ orgId: c.req.header(ORG_HEADER) ?? DEFAULT_ORG }),
  })
}
```

## Read the chart as a contract

A cube describes a set of rows and the operations permitted on them. A measure aggregates rows. A dimension determines which rows belong to each group. A time dimension puts rows into calendar buckets. A filter restricts the population before the result reaches the reader.

| Question | Row meaning | Owner | Check |
|---|---|---|---|
| What is booked by coach? | One booking | D1 Bookings | Sum of groups equals the total |
| How many purchases were observed? | One received event | Icelight Events | Compare distinct message keys with row count |
| How many buyers paid? | One settled payment per business key | Proposed payment ledger | Reconcile with provider |
| Did errors increase? | One log or span | Houston | Use the same service and time range |
| Which reports are popular? | One product interaction | Proposed usage collection | Exclude automated reloads |


Source `icelight/workers/query-api/src/query/handler.ts:348`

```ts
  const schema = { events };
  const db = createBasinDrizzle(getBasinConfig(c.env), schema);

  // Basin SQL is close to the Postgres dialect, so use drizzle-cube's postgres adapter
  const semanticLayer = new SemanticLayerCompiler({
    drizzle: db,
    schema,
```

## Pick the smallest deployment

For internal booking totals, start with D1 and a protected cube endpoint. For behavior over time, add a stream and a historical reader. For operational investigations, use [Houston](houston/markdown/00-overview.md) with a separate access policy. Introduce a second warehouse only after measuring a concrete query that the first path cannot serve.

The [Rocketflare analytics service](rocketflare-plugins/markdown/00-overview.md) shows how a host resolves permissions and supplies a database per request. [Drizby](drizby/markdown/00-overview.md) shows how an analyst can select a connection. [Hemocube](hemocube/markdown/00-overview.md) provides an independent planner in Blood. None of these components is required to send an event to Basin.


Source `rocketflare-plugins/plugins/analytics/src/services/cube-api.ts:33`

```ts
  ctx.guard('read', ANALYTICS_SUBJECT)
  if (await batchTooLong(request)) {
    ctx.badRequest(`A batch may hold at most ${CUBE_BATCH_MAX} queries`, 'cube_batch_too_large')
  }
  const securityContext = buildSecurityContext(ctx.detached())
  const serve = async (db: Database) =>
    createCubeApp({
```



```mermaid
flowchart TD
    N0["Product action"] --> N1["Event stream"] --> N2["Iceberg snapshot"] --> N3["Events cube"] --> N4["History card"]
```

**Key insight.** A common query shape lets a chart switch servers. It cannot make two measures interchangeable. Identify the source of truth, unit, grain and freshness of every card before combining them.

## Continue

[Product guide](markdown/README.md) · [All repositories](README.md) · [Next chapter](markdown/01-architecture.md)
