# @launch-kit/web

The app: a Hono Worker serving the API and the static UI

Source `launch-kit/apps/web/package.json:1`. This page covers `apps/web` at `36524010d225`.

## Where the code lives

`apps/web/src/app.ts`, `apps/web/src/worker.ts`, `apps/web/src/ui/main.ts`, `apps/web/vite.config.ts`, `apps/web/vitest.config.ts`, `apps/web/drizzle.config.ts`.

Selected declarations and module names in source order include `AppDeps`, `createApp`, `Env`, `AppConfig`, `loadConfig`, `oidcConfigured`, `devLoginAllowed`, `rateLimited`, `directNeonHost`, `runMigrations`.


```mermaid
flowchart TD
    N0["launch-kit source tree"] --> N1["apps/web"] --> N2["package.json"] --> N3["@launch-kit/web"]
```

## Dependency boundary

Declared dependencies include `@neondatabase/serverless`, `drizzle-orm`, `hono`, `jose`, `postgres`, `zod`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@launch-kit/web"] --> N1["@neondatabase/serverless"]
```

## Source coverage

This directory contains 31 tracked paths outside nested package directories. The index found declarations in 17. The following files have the most matches. Counts include fields and test helpers.

- `apps/web/src/auth/oidc.ts` · 27 matches
- `apps/web/src/auth/session.ts` · 23 matches
- `apps/web/src/ui/main.ts` · 17 matches
- `apps/web/src/env.ts` · 16 matches

## Read the implementation

Source `launch-kit/apps/web/src/app.ts:13`

```ts
import { and, desc, eq, sql } from 'drizzle-orm'
import { type Context, Hono } from 'hono'
import { csrf } from 'hono/csrf'
import { HTTPException } from 'hono/http-exception'
```

Source `launch-kit/apps/web/src/worker.ts:2`

```ts
import { createApp } from './app'

export default createApp()
```

Source `launch-kit/apps/web/src/ui/main.ts:2`

```ts
import { OIDC_SIGNED_OUT_PATH } from '../auth/paths'

interface Me {
  id: string
```

## Verification

Start with `apps/web/tests/global-setup.ts`, `apps/web/tests/health.test.ts`, `apps/web/tests/helpers.ts`, `apps/web/tests/notes.test.ts`.

Declared script names include `dev:api`, `dev:ui`, `typecheck`, `build`, `build:ui`, `test`, `db:generate`, `db:migrate`, `db:migrate:ci`.

**Integration check.** Resolve `@neondatabase/serverless` in the environment that builds `@launch-kit/web`. Record the version before comparing results across deployments.

## Continue

[launch-kit](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
