# Trace the real application boundaries

A product can present a single analytical interface while routing queries to separate applications. The local checkouts make this boundary visible in the dependencies.

```mermaid
flowchart TD
    N0["Browser"] --> N1["Hono adapter"] --> N2["Compiler"] --> N3["Database adapter"]
```

| Source | Declared Drizzle Cube version | Implication |
|---|---|---|
| D1 Worker | 0.12.2 | Reproduce the booking fixture on this release |
| Icelight query Worker | ^0.10.1 | The lock resolves 0.10.1 |
| Library source | 0.19.0 | Treat newer handlers as candidates until tested |


Source `basin-cube/workers/app/package.json:5`

```json
  "dependencies": {
    "@nivo/heatmap": "^0.99.0",
    "drizzle-cube": "0.12.2",
    "drizzle-orm": "^0.45.4",
    "hono": "^4.13.13",
    "react": "^19.3.1",
    "react-dom": "^19.3.1",
```


Source `icelight/workers/query-api/package.json:18`

```json
    "@icelight/core": "workspace:*",
    "@icelight/sql-guard": "workspace:*",
    "drizzle-cube": "^0.10.1",
    "drizzle-orm": "^0.45.3",
    "hono": "^4.6.0"
  },
  "devDependencies": {
```


Source `drizzle-cube/package.json:1`

```json
{
  "name": "drizzle-cube",
  "version": "0.19.0",
  "description": "Drizzle ORM-first semantic layer with Cube.js compatibility. Type-safe analytics and dashboards with SQL injection protection.",
  "main": "./dist/server/index.js",
  "types": "./dist/server/index.d.ts",
  "type": "module",
```

The application locks resolve different database libraries too. The booking app uses Drizzle ORM 0.45.4 with Hono 4.13.13. Icelight uses Drizzle ORM 0.45.3 with Hono 4.11.4. ORM means object-relational mapper. Check `basin-cube/workers/app/aube-lock.yaml:14` and `icelight/pnpm-lock.yaml:100`. The comment about 0.44.x in `icelight/workers/query-api/src/query/cubes/events.ts:8` is stale for this checkout.

Separate repositories on disk do not link themselves. An application that imports a package by name can run a published version. Inspect the resolved dependency and its type declarations in that application. Test an upgrade in one host at a time. An assertion such as `as any` removes a type check. It cannot reconcile incompatible result shapes.

## Proposed routing contract

Keep the existing versioned query paths behind two explicit application routes. For example, a product gateway could expose `/analytics/live/cubejs-api/v1/load` and `/analytics/history/cubejs-api/v1/load`. Strip only the product prefix when forwarding. Choose the destination from a server registry. Never let the caller supply an upstream address.

1. Authenticate the session. Resolve the requested workspace against memberships.
2. Resolve the report identifier to a permitted source, model version and allowed members.
3. Validate all measures, dimensions, filters, sort keys and time ranges. Reject a mixed-source query before execution.
4. Pass verified context to the selected compiler. Return source and freshness beside the result in the product response.
5. Let a multi-card dashboard display a partial failure explicitly. Preserve a successful live card when the history backend times out.



```mermaid
flowchart TD
    N0["Booking Worker"] --> N1["SQLite"] --> N2["D1"]
```

**Key insight.** A batch can carry multiple questions without defining a join. A query for Bookings.revenue grouped by Events.event needs a relationship and a rule for duplicate events. Neither demo registers such a relationship.

## Decide which example to copy

Use [Hono](../drizzle-cube-hono/markdown/00-overview.md) for the Worker routing pattern. Use [Express](../drizzle-cube-express/markdown/00-overview.md) or [Fastify](../drizzle-cube-fastify/markdown/00-overview.md) for an existing server. The [Next.js route](../drizzle-cube-nextjs/markdown/00-overview.md) dispatches load, meta, sql, dry-run and batch explicitly. Its default branch returns 404. Installing a newer library alone cannot expose a new endpoint there.

## Continue

[Product guide](README.md) · [All repositories](../README.md) · [Next chapter](02-events.md)
