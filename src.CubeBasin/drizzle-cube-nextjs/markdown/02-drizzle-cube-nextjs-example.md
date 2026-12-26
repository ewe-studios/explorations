# drizzle-cube-nextjs-example

Next.js 15 example with drizzle-cube

Source `drizzle-cube-nextjs/package.json:1`. This page covers `.` at `4593e38e9f4c`.

## Where the code lives

`cubes.ts`, `schema.ts`, `next.config.mjs`, `drizzle.config.ts`, `eslint.config.mjs`, `postcss.config.mjs`.

Selected declarations and module names in source order include `allCubes`, `employees`, `departments`, `productivity`, `analyticsPages`, `employeesRelations`, `departmentsRelations`, `productivityRelations`, `schema`, `Schema`.


```mermaid
flowchart TD
    N0["drizzle-cube-nextjs source tree"] --> N1["Root"] --> N2["package.json"] --> N3["drizzle-cube-nextjs-example"]
```

## Dependency boundary

Declared dependencies include `@neondatabase/serverless`, `@nivo/heatmap`, `d3`, `dagre`, `drizzle-cube`, `drizzle-orm`, `next`, `postgres`, `react`, `react-dom`, `react-grid-layout`, `react-is`, `react-resizable`, `reactflow`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["drizzle-cube-nextjs-example"] --> N1["@neondatabase/serverless"]
```

## Read the implementation

Source `drizzle-cube-nextjs/cubes.ts:6`

```ts
import { eq, sql } from 'drizzle-orm'
import { defineCube } from 'drizzle-cube/server'
import type { QueryContext, BaseQueryDefinition, Cube } from 'drizzle-cube/server'
import { employees, departments, productivity } from './schema'
```

Source `drizzle-cube-nextjs/schema.ts:6`

```ts
import { pgTable, integer, text, real, boolean, timestamp, jsonb } from 'drizzle-orm/pg-core'
import { relations } from 'drizzle-orm'

// Employee table
```

Source `drizzle-cube-nextjs/cubes.ts:10`

```ts
import type { Schema } from './schema'

// Forward declarations for circular dependency resolution
let employeesCube: Cube
```

## Verification

Declared script names include `dev`, `build`, `start`, `lint`, `typecheck`, `setup`, `docker:up`, `docker:down`, `docker:reset`, `db:migrate`, `db:seed`, `db:generate`.

**Integration check.** Resolve `@neondatabase/serverless` in the environment that builds `drizzle-cube-nextjs-example`. Record the version before comparing results across deployments.

## Continue

[drizzle-cube-nextjs](00-overview.md) · [Local index](README.md) · [Next chapter](01-architecture.md)
