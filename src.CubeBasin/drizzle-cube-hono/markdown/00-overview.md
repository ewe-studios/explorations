# drizzle-cube-hono — Compose routes in Hono

This example puts query handling and saved analysis routes on one Hono application. It shows where a Worker host can attach business context.

[All repositories](../../README.md) · [drizzle-cube-nextjs](../../drizzle-cube-nextjs/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)

## Execution boundary

The extractor falls back to a demonstration organization. createCubeApp receives the Postgres engine and the registry. The root router mounts this application separately from analytics pages and artificial intelligence routes. A route in one group does not automatically protect the others.

```mermaid
flowchart TD
    N0["Hono context"] --> N1["Security extractor"] --> N2["Cube app"]
```

## What to check in a product

**Key insight.** Save a chart as one member. Try to retrieve its definition and execute its query as another. Check both permissions separately. A title or stored filter can disclose data even when the query returns zero rows.

```mermaid
flowchart TD
    N0["Root router"] --> N1["Analytics pages"] --> N2["Saved layout"]
```

## Source evidence

Source `drizzle-cube-hono/app.ts:34`

```ts
  // For development/demo purposes, allow requests without auth
  if (!authHeader) {
    console.log('⚠️  No authorization header - using default demo user (organisation: 1)')
    return {
      organisationId: 1, // Default demo organisation
      userId: 1,         // Default demo user
```

Source `drizzle-cube-hono/app.ts:162`

```ts
const cubeApp = createCubeApp({
  cubes: allCubes,
  drizzle: db,
  schema,
  extractSecurityContext,
  engineType: 'postgres',
```

Source `drizzle-cube-hono/app.ts:177`

```ts
app.route('/', cubeApp)

// Mount analytics pages API with database access
app.use('/api/analytics-pages/*', async (c, next) => {
  c.set('db', db)
  await next()
```

## Continue

[Architecture and packages](01-architecture.md) · [Local index](README.md)
