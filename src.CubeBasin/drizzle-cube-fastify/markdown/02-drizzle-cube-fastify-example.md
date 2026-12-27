# drizzle-cube-fastify-example

Simple Fastify example with drizzle-cube

Source `drizzle-cube-fastify/package.json:1`. This page covers `.` at `1c7e944699ec`.

## Where the code lives

`server.ts`, `client/src/main.tsx`, `test.ts`, `cubes.ts`, `schema.ts`, `drizzle.config.ts`.

Selected declarations and module names in source order include `allCubes`, `employees`, `departments`, `productivity`, `analyticsPages`, `employeesRelations`, `departmentsRelations`, `productivityRelations`, `schema`, `Schema`.


```mermaid
flowchart TD
    N0["drizzle-cube-fastify source tree"] --> N1["Root"] --> N2["package.json"] --> N3["drizzle-cube-fastify-example"]
```

## Dependency boundary

Declared dependencies include `@fastify/cors`, `@fastify/static`, `@neondatabase/serverless`, `@nivo/heatmap`, `d3`, `dagre`, `drizzle-cube`, `drizzle-orm`, `fastify`, `postgres`, `react`, `react-dom`, `react-grid-layout`, `react-is`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["drizzle-cube-fastify-example"] --> N1["@fastify/cors"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [drizzle-cube / drizzle-cube](../../drizzle-cube/markdown/02-drizzle-cube.md) · `dependencies` · `^0.19.0`

## Source coverage

This directory contains 34 tracked paths outside nested package directories. The index found declarations in 7. The following files have the most matches. Counts include fields and test helpers.

- `schema.ts` · 9 matches
- `server.ts` · 7 matches
- `scripts/seed.ts` · 6 matches
- `cubes.ts` · 4 matches

## Read the implementation

Source `drizzle-cube-fastify/server.ts:5`

```ts
import fastify from 'fastify'
import { cubePlugin } from 'drizzle-cube/adapters/fastify'
import { drizzle } from 'drizzle-orm/postgres-js'
import { drizzle as drizzleNeon } from 'drizzle-orm/neon-http'
```

Source `drizzle-cube-fastify/client/src/main.tsx:1`

```tsx
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'
import './index.css'
```

Source `drizzle-cube-fastify/cubes.ts:6`

```ts
import { eq, sql } from 'drizzle-orm'
import { defineCube } from 'drizzle-cube/server'
import type { QueryContext, BaseQueryDefinition, Cube } from 'drizzle-cube/server'
import { employees, departments, productivity } from './schema'
```

## Verification

Declared script names include `dev`, `dev:server`, `dev:client`, `build`, `build:client`, `start`, `setup`, `docker:up`, `docker:down`, `docker:reset`, `db:migrate`, `db:seed`.

**Integration check.** Resolve `@fastify/cors` in the environment that builds `drizzle-cube-fastify-example`. Record the version before comparing results across deployments.

## Continue

[drizzle-cube-fastify](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
