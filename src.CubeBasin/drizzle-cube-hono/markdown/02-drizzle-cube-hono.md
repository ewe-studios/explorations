# drizzle-cube-hono

Example hono app https://try.drizzle-cube.dev

Source `drizzle-cube-hono/package.json:1`. This page covers `.` at `c7babdd19aae`.

## Where the code lives

`app.ts`, `src/index.ts`, `client/src/main.tsx`, `cubes.ts`, `schema.ts`, `drizzle.config.ts`.

Selected declarations and module names in source order include `allCubes`, `employees`, `departments`, `productivity`, `analyticsPages`, `settings`, `employeesRelations`, `departmentsRelations`, `productivityRelations`, `schema`, `Schema`.


```mermaid
flowchart TD
    N0["drizzle-cube-hono source tree"] --> N1["Root"] --> N2["package.json"] --> N3["drizzle-cube-hono"]
```

## Dependency boundary

Declared dependencies include `@hono/node-server`, `@neondatabase/serverless`, `@nivo/heatmap`, `d3`, `dagre`, `dotenv`, `drizzle-cube`, `drizzle-orm`, `hono`, `postgres`, `react`, `react-dom`, `react-grid-layout`, `react-is`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["drizzle-cube-hono"] --> N1["@hono/node-server"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [drizzle-cube / drizzle-cube](../../drizzle-cube/markdown/02-drizzle-cube.md) · `dependencies` · `^0.19.0`

## Source coverage

This directory contains 42 tracked paths outside nested package directories. The index found declarations in 12. The following files have the most matches. Counts include fields and test helpers.

- `src/ai-routes.ts` · 24 matches
- `scripts/seed.ts` · 11 matches
- `schema.ts` · 10 matches
- `app.ts` · 8 matches

## Read the implementation

Source `drizzle-cube-hono/app.ts:6`

```ts
import { Hono } from 'hono'
import { logger } from 'hono/logger'
import { cors } from 'hono/cors'
import { drizzle } from 'drizzle-orm/postgres-js'
```

Source `drizzle-cube-hono/src/index.ts:5`

```ts
import 'dotenv/config'
import { serve } from '@hono/node-server'
import app from '../app'
```

Source `drizzle-cube-hono/client/src/main.tsx:1`

```tsx
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'
import './index.css'
```

## Verification

Declared script names include `dev`, `dev:server`, `dev:client`, `dev:full`, `build`, `build:client`, `start`, `docker:up`, `docker:down`, `docker:logs`, `docker:reset`, `db:generate`.

**Integration check.** Resolve `@hono/node-server` in the environment that builds `drizzle-cube-hono`. Record the version before comparing results across deployments.

## Continue

[drizzle-cube-hono](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
