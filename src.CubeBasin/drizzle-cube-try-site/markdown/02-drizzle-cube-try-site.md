# drizzle-cube-try-site

Source code for https://try.drizzle-cube.dev

Source `drizzle-cube-try-site/package.json:1`. This page covers `.` at `fdef08265361`.

## Where the code lives

`app.ts`, `src/index.ts`, `src/worker.ts`, `client/src/main.tsx`, `client/src/types/index.ts`, `cubes.ts`.

Selected declarations and module names in source order include `AnalyticsPage`, `CreateAnalyticsPageRequest`, `UpdateAnalyticsPageRequest`, `Notebook`, `CreateNotebookRequest`, `UpdateNotebookRequest`, `allCubes`, `employees`, `departments`, `productivity`, `timeEntries`, `prEvents`, `teams`, `employeeTeams`, `analyticsPages`, `notebooks`.


```mermaid
flowchart TD
    N0["drizzle-cube-try-site source tree"] --> N1["Root"] --> N2["package.json"] --> N3["drizzle-cube-try-site"]
```

## Dependency boundary

Declared dependencies include `@anthropic-ai/sdk`, `@google/generative-ai`, `@hono/node-server`, `@neondatabase/serverless`, `@nivo/heatmap`, `@tanstack/react-query`, `@xyflow/react`, `d3`, `dotenv`, `drizzle-cube`, `drizzle-orm`, `elkjs`, `hono`, `modern-screenshot`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["drizzle-cube-try-site"] --> N1["@anthropic-ai/sdk"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [drizzle-cube / drizzle-cube](../../drizzle-cube/markdown/02-drizzle-cube.md) · `dependencies` · `^0.17.0`

## Source coverage

This directory contains 112 tracked paths outside nested package directories. The index found declarations in 33. The following files have the most matches. Counts include fields and test helpers.

- `client/src/types/index.ts` · 40 matches
- `src/seed-utils.ts` · 35 matches
- `src/ai-routes.ts` · 26 matches
- `src/worker.ts` · 25 matches

## Read the implementation

Source `drizzle-cube-try-site/app.ts:6`

```ts
import { Hono } from 'hono'
import { logger } from 'hono/logger'
import { cors } from 'hono/cors'
import { drizzle } from 'drizzle-orm/postgres-js'
```

Source `drizzle-cube-try-site/src/index.ts:5`

```ts
import 'dotenv/config'
import { serve } from '@hono/node-server'
import app from '../app'
```

Source `drizzle-cube-try-site/app.ts:10`

```ts
import { drizzle as drizzleNeon } from 'drizzle-orm/neon-http'
import postgres from 'postgres'
import { neon } from '@neondatabase/serverless'
import { createCubeApp } from 'drizzle-cube/adapters/hono'
```

## Verification

Declared script names include `preinstall`, `dev`, `dev:server`, `dev:worker`, `dev:client`, `dev:full`, `build`, `build:client`, `build:worker`, `build:full`, `start`, `deploy`.

**Integration check.** Resolve `@anthropic-ai/sdk` in the environment that builds `drizzle-cube-try-site`. Record the version before comparing results across deployments.

## Continue

[drizzle-cube-try-site](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
