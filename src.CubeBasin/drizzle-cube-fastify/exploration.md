---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube-fastify
repository: git@github.com:cliftonc/drizzle-cube-fastify
explored_at: 2026-12-26T16:02:59+00:00
language: JavaScript, TypeScript
---
# drizzle-cube-fastify — Install the Fastify plugin

Fastify installs cube handling as a plugin. The bootstrap code awaits registration alongside static assets and browser origin policy.

[All repositories](../README.md) · [drizzle-cube-hono](../drizzle-cube-hono/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The registration options carry allCubes, the database, the schema and the extractor. The demonstration returns organisationId 1. Place the authentication hook in a scope that encloses the registered plugin.

```mermaid
flowchart TD
    N0["Fastify"] --> N1["Plugin registration"] --> N2["Cube handlers"]
```

## What to check in a product

**Key insight.** A valid browser origin does not establish an organization. Test an unauthenticated load and a permitted load through the same plugin scope. Verify that startup fails visibly if registration throws. A static page can otherwise look healthy during a query outage.

```mermaid
flowchart TD
    N0["Request"] --> N1["Fixed organisation"] --> N2["Postgres query"]
```

## Source evidence

Source `drizzle-cube-fastify/server.ts:38`

```ts
const extractSecurityContext = async (_request: any) => {
  return {
    organisationId: 1,
    userId: 1
  }
}
```

Source `drizzle-cube-fastify/server.ts:54`

```ts
    await app.register(import('@fastify/cors'), {
      origin: ['http://localhost:4010', 'http://localhost:4011'],
      credentials: true
    })

    // Register static file plugin
```

Source `drizzle-cube-fastify/server.ts:66`

```ts
    await app.register(cubePlugin, {
      cubes: allCubes,
      drizzle: db as any,
      schema,
      extractSecurityContext,
      engineType: 'postgres'
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube-fastify`

Remote `git@github.com:cliftonc/drizzle-cube-fastify`

Revision `1c7e944699ece7d610ab343d511194ef0f25ac3e` · 1.0.0 · TypeScript, JavaScript

Repository owner `cliftonc` · License record `No top-level license located`
