---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/fling
repository: git@github.com:nearform/fling.git
explored_at: 2026-12-26T16:02:59+00:00
language: TypeScript, JavaScript
---
# fling — Count views of a shared site

Fling publishes sites and collects view signals. The application separates a site observation from a public metadata read.

[All repositories](../README.md) · [icelight](../icelight/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The site observation path can increment a counter and flush due work. The response disables storage by intermediaries. The instance metadata endpoint explicitly permits caching. Those routes have different counting semantics.

```mermaid
flowchart TD
    N0["Site seen"] --> N1["View counter"] --> N2["Flush when due"]
```

## What to check in a product

**Key insight.** Open the same link twice from one browser. Two observations can represent one visitor. Choose whether the product reports observations or unique visitors before selecting an aggregation. Exclude metadata requests from page counts.

```mermaid
flowchart TD
    N0["Metadata request"] --> N1["Instance settings"] --> N2["Cacheable response"]
```

## Source evidence

Source `fling/apps/api/src/app.ts:46`

```ts
export function createApp(deps: Deps, opts: AppOptions = {}) {
  const app = new Hono<AppEnv>()
  app.onError(errorHandler)
  app.notFound(notFoundHandler)
  app.use('*', async (c, next) => {
    c.set('deps', deps)
```

Source `fling/apps/api/src/app.ts:65`

```ts
    app.post(SITE_SEEN_PATH, async c => {
      const siteId = (c.req.header(SERVER_SITE_HEADER) ?? '').split('/')[0]
      if (siteId) {
        views.count(siteId)
        await views.flushDue()
      }
```

Source `fling/apps/api/src/app.ts:76`

```ts
  app.get(INSTANCE_METADATA_PATH, c => {
    c.header('Cache-Control', `public, max-age=${INSTANCE_METADATA_MAX_AGE}`)
    c.header('Access-Control-Allow-Origin', '*')
    const d = c.get('deps')
    return c.json(
      instanceMetadata(d.config, { serverData: serverDataOn(d), realtime: siteRealtimeOn(d) })
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/fling`

Remote `git@github.com:nearform/fling.git`

Revision `22f3b9d0bb8045519b751820a6e54cabf2a1ddf5` · 0.29.0 · TypeScript, JavaScript

Repository owner `nearform` · License record `LICENSE`
