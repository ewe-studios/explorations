---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizby
repository: git@github.com:cliftonc/drizby.git
explored_at: 2026-12-26T16:02:59+00:00
language: TypeScript, JavaScript
---
# drizby — A connection-aware analysis application

Drizby puts an exploration interface over multiple database connections. Each managed connection supplies its own semantic layer.

[All repositories](../README.md) · [drizzle-cube](../drizzle-cube/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

getCubeApp checks a map keyed by connection identifier. A missing managed connection returns null. A new app reads agent settings and the interactive tool option before creation. It receives the managed layer and a context extractor. The invalidation function lets the host discard a stale app.

```mermaid
flowchart TD
    N0["Connection selection"] --> N1["Connection manager"] --> N2["Managed semantic layer"] --> N3["Cube app"]
```

## What to check in a product

**Key insight.** Switch between two connections that both define Revenue. Verify the permitted connection before resolving the cached app. Include connection and model revision in result keys. Removing one connection must leave the other available. Application reuse and row caching have separate lifetimes.

```mermaid
flowchart TD
    N0["Schema edit"] --> N1["Invalidate connection"] --> N2["Build fresh app"]
```

## Source evidence

Source `drizby/app.ts:230`

```ts
async function requireBearerOrSessionAuth(c: any, next: any) {
  c.set('db', db as DrizzleDatabase)

  // Dev mode: accept fixed API key
  const isDev = process.env.NODE_ENV !== 'production'
  const devApiKey = process.env.DEV_API_KEY
```

Source `drizby/app.ts:279`

```ts
async function getCubeApp(connectionId: number) {
  if (cubeAppCache.has(connectionId)) return cubeAppCache.get(connectionId)!

  const managed = connectionManager.get(connectionId)
  if (!managed) return null
```

Source `drizby/app.ts:314`

```ts
export function invalidateCubeAppCache(connectionId?: number) {
  if (connectionId !== undefined) cubeAppCache.delete(connectionId)
  else cubeAppCache.clear()
}

// GET /cubejs-api/v1/meta — return metadata for a single connection
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizby`

Remote `git@github.com:cliftonc/drizby.git`

Revision `d2d7c70e54ba45b18d1f548fec252d99336e7e5a` · 0.1.56 · TypeScript, JavaScript

Repository owner `cliftonc` · License record `LICENSE`
