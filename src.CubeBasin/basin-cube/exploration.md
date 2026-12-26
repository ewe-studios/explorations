---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/basin-cube
repository: git@github.com:joeblew999/basin-cube.git
explored_at: 2026-12-26T16:02:59+00:00
language: TypeScript
---
# basin-cube — Live bookings in D1

The Worker answers live booking questions. Its separate deployment tasks can provision Icelight. The application registers only Bookings. A single request cannot ask this application to join Events.

[All repositories](../README.md) · [drizzle-cube](../drizzle-cube/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The database binding enters through workers/app/src/worker.ts. Each request builds a Hono application. Drizzle maps the table to SQLite. The context reads x-organisation-id and falls back to remy. The cube puts equality on org_id in the base relation. A measure defines how to aggregate rows. A dimension defines how to split them. Revenue sums amount. Count uses the booking key.

```mermaid
flowchart TD
    N0["Worker DB binding"] --> N1["createApp"] --> N2["Bookings"] --> N3["SQLite aggregate"]
```

## What to check in a product

**Key insight.** Run the same measure with and without the coach dimension. The migration seeds four rows for org-a and a 9999 sentinel for org-b. A result of 11799 exposes a missing predicate. A caller who selects org-b can still get the sentinel legitimately under this demo contract. The isolation test proves filtering only.

```mermaid
flowchart TD
    N0["org-a"] --> N1["Remy 1200 and Nok 600"] --> N2["1800 total"]
```

## Source evidence

Source `basin-cube/workers/app/src/app.ts:7`

```ts
export const ORG_HEADER = 'x-organisation-id'
export const DEFAULT_ORG = 'remy'

export function createApp(d1: AnyD1Database) {
  return createCubeApp({
    cubes: [bookingsCube], drizzle: drizzle(d1, { schema }) as any, schema, engineType: 'sqlite',
```

Source `basin-cube/workers/app/src/cubes.ts:6`

```ts
export const bookingsCube = defineCube('Bookings', {
  sql: (ctx) => ({ from: bookings, where: eq(bookings.orgId, ctx.securityContext.orgId as string) }),
  measures: {
    count: { name: 'count', type: 'count', sql: bookings.id },
    revenue: { name: 'revenue', type: 'sum', sql: bookings.amount },
  },
```

Source `basin-cube/workers/app/test/checks.ts:39`

```ts
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${label}  [HTTP ${res.status}]`)
  console.log('      ', JSON.stringify(rows ?? body).slice(0, 300))
}

await q('1 totals (tenant filter keeps org-b out)', { measures: ['Bookings.count', 'Bookings.revenue'] },
  (d) => d.length === 1 && Number(d[0]['Bookings.count']) === 4 && Number(d[0]['Bookings.revenue']) === 1800)
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/basin-cube`

Remote `git@github.com:joeblew999/basin-cube.git`

Revision `48126c22445ce7b3a4fbe64ca52fb2952b53d827` · use revision for version · TypeScript

Repository owner `joeblew999` · License record `No top-level license located`
