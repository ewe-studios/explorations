# drizzle-cube-express-example

Simple Express example with drizzle-cube

Source `drizzle-cube-express/package.json:1`. This page covers `.` at `386bb54ad319`.

## Where the code lives

`server.ts`, `client/src/main.tsx`, `cubes.ts`, `schema.ts`, `drizzle.config.ts`, `scripts/seed.ts`.

Selected declarations and module names in source order include `allCubes`, `employees`, `departments`, `productivity`, `analyticsPages`, `employeesRelations`, `departmentsRelations`, `productivityRelations`, `schema`, `Schema`.


```mermaid
flowchart TD
    N0["drizzle-cube-express source tree"] --> N1["Root"] --> N2["package.json"] --> N3["drizzle-cube-express-example"]
```

## Dependency boundary

Declared dependencies include `@neondatabase/serverless`, `@nivo/heatmap`, `cors`, `d3`, `dagre`, `drizzle-cube`, `drizzle-orm`, `express`, `postgres`, `react`, `react-dom`, `react-grid-layout`, `react-is`, `react-resizable`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["drizzle-cube-express-example"] --> N1["@neondatabase/serverless"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [drizzle-cube / drizzle-cube](../../drizzle-cube/markdown/02-drizzle-cube.md) · `dependencies` · `^0.19.0`

## Source coverage

This directory contains 34 tracked paths outside nested package directories. The index found declarations in 7. The following files have the most matches. Counts include fields and test helpers.

- `schema.ts` · 9 matches
- `server.ts` · 8 matches
- `scripts/seed.ts` · 6 matches
- `cubes.ts` · 4 matches

## Read the implementation

Source `drizzle-cube-express/server.ts:5`

```ts
import express from 'express'
import cors from 'cors'
import { createCubeRouter } from 'drizzle-cube/adapters/express'
import { drizzle } from 'drizzle-orm/postgres-js'
```

Source `drizzle-cube-express/client/src/main.tsx:1`

```tsx
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'
import './index.css'
```

Source `drizzle-cube-express/cubes.ts:6`

```ts
import { eq, sql } from 'drizzle-orm'
import { defineCube } from 'drizzle-cube/server'
import type { QueryContext, BaseQueryDefinition, Cube } from 'drizzle-cube/server'
import { employees, departments, productivity } from './schema'
```

## Verification

Declared script names include `dev`, `dev:server`, `dev:client`, `build`, `build:client`, `start`, `setup`, `docker:up`, `docker:down`, `docker:reset`, `db:migrate`, `db:seed`.

**Integration check.** Resolve `@neondatabase/serverless` in the environment that builds `drizzle-cube-express-example`. Record the version before comparing results across deployments.

## Continue

[drizzle-cube-express](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
