---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/rocketflare-plugins
repository: git@github.com:rocketflare-dev/rocketflare-plugins.git
explored_at: 2026-12-26T16:02:59+00:00
language: TypeScript, JavaScript
---
# rocketflare-plugins — A tenant-aware cube service

The analytics plugin contributes a service, dashboard contracts and cube tools to a host. Its service is a model for connecting application permissions to the query compiler.

[All repositories](../README.md) · [rocketflare-launch](../rocketflare-launch/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The host owns the database handle for the request. The service captures a detached context so the library can ask for scope after the initial handler call. Individual cube definitions must use tenantIdOf. The application owns the Model Context Protocol endpoint. The embedded server is disabled to avoid a second route around application policy.

```mermaid
flowchart TD
    N0["Request context"] --> N1["Analytics permission"] --> N2["Detached context"] --> N3["Cube predicate"]
```

## What to check in a product

**Key insight.** Register a new cube and forget its test case. The host can compare registry names with case names and reject that build. Use the seed callback to place a conflicting value in each tenant. Compare actual rows on both sides. An empty result for both tenants must also fail.

```mermaid
flowchart TD
    N0["Registry"] --> N1["Isolation cases"] --> N2["Two tenants"] --> N3["Compare rows"]
```

## Source evidence

Source `rocketflare-plugins/plugins/analytics/src/services/cube-api.ts:32`

```ts
export async function serveCubeApiAs(ctx: RequestCtx, request: Request): Promise<Response> {
  ctx.guard('read', ANALYTICS_SUBJECT)
  if (await batchTooLong(request)) {
    ctx.badRequest(`A batch may hold at most ${CUBE_BATCH_MAX} queries`, 'cube_batch_too_large')
  }
  const securityContext = buildSecurityContext(ctx.detached())
```

Source `rocketflare-plugins/plugins/analytics/src/services/cube-api.ts:45`

```ts
}

/** Malformed JSON is the library's to answer; only a readable, over-long batch is refused here. */
async function batchTooLong(request: Request): Promise<boolean> {
  if (request.method !== 'POST' || !/\/batch\/?$/.test(new URL(request.url).pathname)) return false
  const body = (await request
```

Source `rocketflare-plugins/plugins/analytics/src/testing.ts:15`

```ts
export interface CubeIsolationCase {
  /** The cube's `name`, which is what the coverage assertion matches on. */
  cube: string
  /** Rows for this cube's table, for ONE of the two seeded tenants. */
  seed?: (db: Database, ctx: { tenantId: string; userId: string }) => Promise<void>
  /** A `POST /cubejs-api/v1/load` query body. */
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/rocketflare-plugins`

Remote `git@github.com:rocketflare-dev/rocketflare-plugins.git`

Revision `032711337618e1d01de8c87596da21b432dbc959` · use revision for version · TypeScript, JavaScript

Repository owner `rocketflare-dev` · License record `LICENSE`
