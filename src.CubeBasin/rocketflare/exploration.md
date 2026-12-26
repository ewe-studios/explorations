---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/rocketflare
repository: git@github.com:rocketflare-dev/rocketflare.git
explored_at: 2026-12-26T16:02:59+00:00
language: JavaScript, TypeScript
---
# rocketflare — Assemble the application host

Rocketflare supplies host infrastructure for applications and plugins. Analytics needs its membership decision, request database and route lifecycle.

[All repositories](../README.md) · [rocketflare-plugins](../rocketflare-plugins/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The web application assembles units and middleware. The Worker adds queue and scheduled handlers separately. This split allows a request test to exercise the application without constructing every Worker class. Analytics code can receive context through the host.

```mermaid
flowchart TD
    N0["Application units"] --> N1["Hono assembly"] --> N2["Middleware"]
```

## What to check in a product

**Key insight.** Test membership removal between two requests from one session. Reject the second request before a cached result can be returned. Check plugin installation separately. Host support for a plugin does not imply it is active.

```mermaid
flowchart TD
    N0["Host context"] --> N1["Plugin route"] --> N2["Application response"]
```

## Source evidence

Source `rocketflare/apps/web/src/api/index.ts:8`

```ts

import { aguiRouter } from '@rocketflare/kit-ai/chat/agui-router'
import { CORE_SUBJECTS } from '@rocketflare/kit-contracts/registry/permissions'
import { uploadTargets } from '@rocketflare/kit-core/files/upload-targets'
import { LOCAL_UPLOAD_PREFIX, MAX_WORKER_UPLOAD_BYTES } from '@rocketflare/kit-core/files/uploads'
import {
```

Source `rocketflare/apps/web/src/api/index.ts:124`

```ts

  // A unit's outside mounts (an exact path below /api, with a reason): a public one joins the
  // public mounts, an authed one the authed table. One on a kit route (read from the app built over
  // the kit's units alone), another unit's prefix or another outside path stops the app here.
  const outside = outsideMountTables(units)
  assertOutsideMounts(units, () => kitApiPrefixes(createApp(units.filter(u => u.kind === 'kit'))))
```

Source `rocketflare/apps/web/src/api/index.ts:167`

```ts
  app.use('*', contractsMiddleware(kit.contracts))
  // The kit's CSP takes the app's https origins (`APP_CSP_SOURCES`, `./csp-sources.ts`) and each
  //    unit's `cspSources`, checked here, when the app is built (`middleware/security-headers.ts`).
  app.use('*', createSecurityHeaders(units, APP_CSP_SOURCES))
  // 4b. The app's own headers and every unit's `responseHeaders`, inside the kit's: refused at build
  //    for a name the kit owns or two sources set (`middleware/response-headers.ts`).
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/rocketflare`

Remote `git@github.com:rocketflare-dev/rocketflare.git`

Revision `9d7205085f7978d93b55e3ca84f19b5cf3923df2` · 1.17.1 · TypeScript, JavaScript

Repository owner `rocketflare-dev` · License record `LICENSE`
