---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube-express
repository: git@github.com:cliftonc/drizzle-cube-express.git
explored_at: 2026-12-26T16:02:59+00:00
language: JavaScript, TypeScript
---
# drizzle-cube-express — Mount an Express router

This example mounts a cube router inside an Express server. The application owns the database connection and the surrounding middleware.

[All repositories](../README.md) · [drizzle-cube-fastify](../drizzle-cube-fastify/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The extractor accepts request and response objects but supplies a constant organization. createCubeRouter receives the cube registry, database, schema and Postgres engine. Inspect the mount point before adding any external path prefix.

```mermaid
flowchart TD
    N0["Express"] --> N1["createCubeRouter"] --> N2["Postgres"]
```

## What to check in a product

**Key insight.** Send metadata and load through the actual application prefix. A repeated prefix fails before the compiler runs. Replace the constant identity before exposing the router. Then send the same query as two users and compare the returned groups.

```mermaid
flowchart TD
    N0["Demo caller"] --> N1["Fixed organisation 1"] --> N2["Shared data"]
```

## Source evidence

Source `drizzle-cube-express/server.ts:46`

```ts
const extractSecurityContext = async (_req: any, _res: any) => {
  return {
    organisationId: 1,
    userId: 1
  }
}
```

Source `drizzle-cube-express/server.ts:54`

```ts
const cubeRouter = createCubeRouter({
  cubes: allCubes,
  drizzle: db as any,
  schema,
  extractSecurityContext,
  engineType: 'postgres'
```

Source `drizzle-cube-express/server.ts:62`

```ts
app.use('/', cubeRouter)

// Serve static files from client dist
app.use(express.static('client/dist'))

// Root endpoint
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube-express`

Remote `git@github.com:cliftonc/drizzle-cube-express.git`

Revision `386bb54ad319469590cebe76d2b8fb7db7071a56` · 1.0.0 · TypeScript, JavaScript

Repository owner `cliftonc` · License record `No top-level license located`
