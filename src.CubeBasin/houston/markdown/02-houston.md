# houston

Houston analyzes logs, spans and metrics. Its telemetry model is useful when a product owner wants to explain a change in conversion with a change in service behavior.

Source `houston/package.json:1`. This page covers `.` at `15edbd4545ab`.

## Where the code lives

`src/main.tsx`, `worker/index.ts`, `worker/auth/cli.ts`, `worker/auth/index.ts`, `worker/lib/cube/app.ts`, `worker/lib/cube/cubes/index.ts`.

Selected declarations and module names in source order include `app`, `cliAuth`, `cliTokens`, `auth`, `signInMethods`, `CUBE_BASE`, `PROJECT_HEADER`, `RANGE_HEADER`, `MODEL_HEADER`, `windowSearch`, `CACHE_KEY_PREFIX`, `cacheTtlMs`, `clearCubeCache`, `cacheProvider`, `cacheKeyContext`, `requestQueries`.


```mermaid
flowchart TD
    N0["houston source tree"] --> N1["Root"] --> N2["package.json"] --> N3["houston"]
```

## Dependency boundary

Declared dependencies include `@bufbuild/protobuf`, `@fontsource-variable/ibm-plex-sans`, `@fontsource-variable/jetbrains-mono`, `drizzle-cube`, `drizzle-orm`, `hono`, `react`, `react-dom`, `react-grid-layout`, `react-is`, `recharts`, `zod`, `zustand`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["houston"] --> N1["@bufbuild/protobuf"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [drizzle-cube / drizzle-cube](../../drizzle-cube/markdown/02-drizzle-cube.md) · `dependencies` · `^0.15.5`

## Source coverage

This directory contains 396 tracked paths outside nested package directories. The index found declarations in 308. The following files have the most matches. Counts include fields and test helpers.

- `worker/worker-configuration.d.ts` · 4329 matches
- `worker/lib/monitors/store.ts` · 113 matches
- `shared/otlp/gen/opentelemetry/proto/metrics/v1/metrics_pb.ts` · 105 matches
- `shared/monitors.ts` · 83 matches

## Read the implementation

Source `houston/src/main.tsx:1`

```tsx
import './zod-config'
import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import '@fontsource-variable/ibm-plex-sans'
```

Source `houston/worker/index.ts:1`

```ts
import { Hono } from 'hono'
import { auth, cliTokens, requireUser, signInMethods, type AppEnv } from './auth'
import { admin } from './admin'
import { projectRefs } from './projects'
```

Source `houston/worker/auth/cli.ts:8`

```ts
import { Hono, type Context } from 'hono'
import { appOrigin } from '../lib/auth-utils'
import { authLimit } from '../lib/rate-limit'
import { cleanName, confirmLogin, listTokens, lookupLogin, pollLogin, revokeToken, startLogin } from '../lib/cli-tokens'
```

## Verification

Start with `shared/ask.test.ts`, `shared/chart.test.ts`, `shared/cli-code.test.ts`, `shared/colors.test.ts`.

Declared script names include `dev`, `build`, `preview`, `test`, `typecheck`, `cf-typegen`, `db:migrate:local`, `db:migrate:remote`, `deploy:config`, `deploy`, `cli`, `cli:parity`.

**Integration check.** Resolve `@bufbuild/protobuf` in the environment that builds `houston`. Record the version before comparing results across deployments.

## Continue

[Follow this integration across projects](../../markdown/13-engine-parity.md)

[houston](00-overview.md) · [Local index](README.md) · [Next chapter](03-rocketflare-houston.md)
