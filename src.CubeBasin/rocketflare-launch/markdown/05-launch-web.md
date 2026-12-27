# @launch/web

Launch kit web app: Hono API + React UI on Cloudflare Workers, Postgres (Neon serverless or Hyperdrive) + Drizzle

Source `rocketflare-launch/apps/web/package.json:1`. This page covers `apps/web` at `64f8d882090a`.

## Where the code lives

`apps/web/src/worker.ts`, `apps/web/src/ui/main.tsx`, `apps/web/src/api/index.ts`, `apps/web/src/plugins/server.ts`, `apps/web/src/permissions/index.ts`, `apps/web/src/sandbox-host/worker.ts`.

Selected declarations and module names in source order include `SERVER_PLUGINS`, `serverPlugins`, `sandboxHostConfig`, `hostCall`, `SandboxHost`, `analyticsServer`, `cliAuthRouter`, `validateCliRedirectUri`, `ADMIN_KEY_FORBIDDEN`, `authRouter`.


```mermaid
flowchart TD
    N0["rocketflare-launch source tree"] --> N1["apps/web"] --> N2["package.json"] --> N3["@launch/web"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@launch/shared`.

Declared dependencies include `@ag-ui/core`, `@ag-ui/encoder`, `@ag-ui/proto`, `@anthropic-ai/sdk`, `@casl/ability`, `@casl/react`, `@cloudflare/puppeteer`, `@cloudflare/sandbox`, `@earendil-works/pi-ai`, `@earendil-works/pi-durable`, `@heroicons/react`, `@hono/zod-validator`, `@launch/shared`, `@neondatabase/serverless`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@launch/web"] --> N1["@ag-ui/core"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [cfld / @cliftonc/cfld](../../cfld/markdown/02-cliftonc-cfld.md) · `devDependencies` · `^0.2.5`
- [drizzle-cube / drizzle-cube](../../drizzle-cube/markdown/02-drizzle-cube.md) · `dependencies` · `0.8.3`
- [rocketflare-launch / @launch/shared](06-launch-shared.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 1485 tracked paths outside nested package directories. The index found declarations in 1275. The following files have the most matches. Counts include fields and test helpers.

- `apps/web/worker-configuration.d.ts` · 3982 matches
- `apps/web/src/api/services/launch/github-app.ts` · 244 matches
- `apps/web/tests/helpers/fake-cloud/github.ts` · 196 matches
- `apps/web/src/api/services/sessions/kit-dev.ts` · 152 matches

## Read the implementation

Source `rocketflare-launch/apps/web/src/worker.ts:26`

```ts
import { app } from './api/index'
import { handlePreview, previewHostOf } from './api/preview/gateway'
import { handleUnclaimedHost, unclaimedHostOf } from './api/preview/unclaimed-host'
import { queue } from './api/queue'
```

Source `rocketflare-launch/apps/web/src/ui/main.tsx:1`

```tsx
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'
import './index.css'
```

Source `rocketflare-launch/apps/web/src/api/index.ts:8`

```ts
import type { Hono, MiddlewareHandler } from 'hono'
import { serverPlugins } from '../plugins/server'
import { authMiddleware, globalAdminMiddleware, platformAdminMiddleware } from './middleware/auth'
import { ciBodyLimit, isUploadPath, jsonBodyLimit } from './middleware/body-limit'
```

## Verification

Start with `apps/web/docker-compose.test.yml`, `apps/web/src/plugins/analytics/tests/api/analytics-pages.test.ts`, `apps/web/src/plugins/analytics/tests/api/cube-isolation.test.ts`, `apps/web/src/plugins/analytics/tests/api/dashboard-visibility.test.ts`.

Declared script names include `dev`, `dev:stop`, `dev:status`, `preview:placeholder`, `dev:api`, `dev:ui`, `dev:tunnel`, `dev:db:up`, `dev:db:down`, `dev:db:status`, `types`, `typecheck`.

**Integration check.** Resolve `@ag-ui/core` in the environment that builds `@launch/web`. Record the version before comparing results across deployments.

## Continue

[rocketflare-launch](00-overview.md) · [Local index](README.md) · [Next chapter](06-launch-shared.md)
