---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube
repository: git@github.com:cliftonc/drizzle-cube.git
explored_at: 2026-12-26T16:02:59+00:00
language: TypeScript, JavaScript
---
# drizzle-cube — How a named measure becomes a query

Drizzle Cube translates business names into database operations. The host supplies tables, cube definitions, a database adapter and a function that resolves access for each caller.

[All repositories](../README.md) · [basin-cube](../basin-cube/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The Hono adapter passes a request port and a deferred context function to the common handler. The executor resolves the mode and validates the query before cache lookup. It includes the security context and optional cube set key in key generation. On a miss it enters the configured row security context. It dispatches the mode and annotates the result with dimension categories.

```mermaid
flowchart TD
    N0["Hono port"] --> N1["Shared handler"] --> N2["Semantic layer"] --> N3["Executor"]
```

## What to check in a product

**Key insight.** For Bookings.revenue by coach, the host defines both the sum and the permitted rows. A filter on Nok narrows that relation. It cannot grant membership. A cache hit skips the database transaction. Resolve permissions before lookup and invalidate results when those permissions change.

```mermaid
flowchart TD
    N0["Resolve mode"] --> N1["Validate"] --> N2["Read cache"] --> N3["Execute on miss"]
```

## Source evidence

Source `drizzle-cube/src/adapters/hono/index.ts:266`

```ts
  app.post(`${basePath}/load`, (c) => httpHandler.handleLoadPost(createHonoPort(c), baseContext(c)))
  app.get(`${basePath}/load`, (c) => httpHandler.handleLoadGet(createHonoPort(c), baseContext(c)))
  app.post(`${basePath}/batch`, (c) => httpHandler.handleBatchPost(createHonoPort(c), baseContext(c)))
  app.get(`${basePath}/meta`, (c) => httpHandler.handleMetaGet(createHonoPort(c), baseContext(c)))
  app.post(`${basePath}/sql`, (c) => httpHandler.handleSqlPost(createHonoPort(c), baseContext(c)))
  app.get(`${basePath}/sql`, (c) => httpHandler.handleSqlGet(createHonoPort(c), baseContext(c)))
```

Source `drizzle-cube/src/server/executor.ts:173`

```ts
      const mode = this.modeRouter.resolveMode(query)
      this.modeRouter.validateForMode(mode, cubes, query)

      // Check cache BEFORE expensive operations (after validation, includes security context)
      // Entries older than max-age are a miss; max-age 0 (or skipCache) skips the
      // lookup. The fresh result is still cached later either way.
```

Source `drizzle-cube/src/server/executor.ts:184`

```ts
      // meaningfully. A future optimisation could split them out.
      const result = cached ?? await this.withRLSContext(securityContext, () =>
        this.executeQueryByModeWithCache(mode, cubes, query, securityContext, cacheKey)
      )
      return withDimensionCategoryAnnotations(result, cubes)
    } catch (error) {
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube`

Remote `git@github.com:cliftonc/drizzle-cube.git`

Revision `66e9366bb507f947248874c7c01c64f174390c67` · 0.19.0 · TypeScript, JavaScript

Repository owner `cliftonc` · License record `LICENSE`
