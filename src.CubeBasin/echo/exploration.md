---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/echo
repository: git@github.com:rocketflare-dev/echo.git
explored_at: 2026-12-26T16:02:59+00:00
language: JavaScript, TypeScript
---
# echo — Measure collaboration without collecting messages

Echo is a workspace chat application built on the same host family. It provides a concrete producer scenario for product analytics.

[All repositories](../README.md) · [rocketflare](../rocketflare/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

createApp accepts units and attaches error handling and configuration middleware. The Worker can invoke the web application separately from background work. An analytics integration should observe a successful message write at the domain boundary.

```mermaid
flowchart TD
    N0["Workspace application"] --> N1["Hono router"] --> N2["Middleware"]
```

## What to check in a product

**Key insight.** Count one send after commit. Count a retry with the same message key once. Store a pseudonymous sender, workspace and time. Omit message text and attachments. A person who belongs to two workspaces contributes to two workspace totals.

```mermaid
flowchart TD
    N0["Proposed send success"] --> N1["Workspace count"] --> N2["Daily active senders"]
```

## Source evidence

Source `echo/apps/web/src/api/index.ts:124`

```ts
export function createApp(units: readonly AppUnit[]): Hono<AppEnv> {
  const app = createRouter()

  // A unit's outside mounts (an exact path below /api, with a reason): a public one joins the
  // public mounts, an authed one the authed table. One on a kit route (read from the app built over
  // the kit's units alone), another unit's prefix or another outside path stops the app here.
```

Source `echo/apps/web/src/api/index.ts:145`

```ts
  app.onError(errorHandler)
  app.notFound(notFoundHandler)

  /**
   * The runtime's own namespace, answered BEFORE the logger so it never reaches the app at all.
   * `wrangler dev` sends its reload control to the Worker on `/cdn-cgi/ProxyWorker/pause|play`
```

Source `echo/apps/web/src/api/index.ts:171`

```ts
  app.use('*', configMiddleware(kit.config))
  app.use(
    '*',
    platformMiddleware(c => kit.platform(c.env, c.get('config')))
  )
  app.use('*', unitsMiddleware(units))
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/echo`

Remote `git@github.com:rocketflare-dev/echo.git`

Revision `68a5dd9c3f3d9a4588fe56ed124e3f32286f8eac` · 0.7.2 · TypeScript, JavaScript

Repository owner `rocketflare-dev` · License record `LICENSE`
