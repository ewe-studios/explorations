# @fling/platform-cloudflare

Maps Cloudflare bindings to the Fling platform interfaces.

Source `fling/platforms/cloudflare/package.json:1`. This page covers `platforms/cloudflare` at `22f3b9d0bb80`.

## Where the code lives

`platforms/cloudflare/src/worker.ts`, `platforms/cloudflare/vitest.config.ts`, `platforms/cloudflare/src/env.ts`, `platforms/cloudflare/src/deps.ts`, `platforms/cloudflare/src/live.ts`, `platforms/cloudflare/src/sites.ts`.

Selected declarations and module names in source order include `Bindings`, `Env`, `stringVars`, `CLOUDFLARE_DRIVERS`, `buildCloudflareDeps`, `LIVE_PATH`, `handleLiveUpgrade`, `DurableObjectLiveHub`, `LiveRoom`, `SitesOptions`, `handleSiteRequest`.


```mermaid
flowchart TD
    N0["fling source tree"] --> N1["platforms/cloudflare"] --> N2["package.json"] --> N3["@fling/platform-cloudflare"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@fling/api`, `@fling/shared`.

Declared dependencies include `@fling/api`, `@fling/shared`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@fling/platform-cloudflare"] --> N1["@fling/api"]
```

## Read the implementation

Source `fling/platforms/cloudflare/src/worker.ts:29`

```ts
import type { ExecutionContext, ScheduledController } from '@cloudflare/workers-types'
import { isApiPath, MCPB_PATH, uiHeaders } from '@fling/api/app-host'
import { purgeExpiredExtra, runTick, type TickExtra } from '@fling/api/runtime'
import type { Deps } from '@fling/api/types'
```

Source `fling/platforms/cloudflare/vitest.config.ts:1`

```ts
import { defineConfig } from 'vitest/config'
import { sharedTest } from '../../vitest.shared.ts'

export default defineConfig({ test: sharedTest })
```

Source `fling/platforms/cloudflare/src/env.ts:7`

```ts
import type {
  D1Database,
  DurableObjectNamespace,
  Fetcher,
```

## Verification

Start with `platforms/cloudflare/tests/conformance.test.ts`, `platforms/cloudflare/tests/d1.test.ts`, `platforms/cloudflare/tests/deploy-config.test.ts`, `platforms/cloudflare/tests/live-worker.ts`.

Declared script names include `typecheck`, `test`, `build`, `dev`, `migrate`, `render-config`, `setup`, `bench:publish`, `deploy`.

**Integration check.** Resolve `@fling/api` in the environment that builds `@fling/platform-cloudflare`. Record the version before comparing results across deployments.

## Continue

[fling](00-overview.md) · [Local index](README.md) · [Next chapter](14-fling-platform-gcp.md)
