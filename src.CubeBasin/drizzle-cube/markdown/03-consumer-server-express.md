# consumer-server-express

Exercises the published library from a separate consumer environment. Check its dependency list when a build succeeds inside the library but fails in consumer-server-express.

Source `drizzle-cube/consumers/server-express/package.json:1`. This page covers `consumers/server-express` at `66e9366bb507`.

## Where the code lives

`consumers/server-express/types.ts`, `consumers/server-express/check.mjs`.

Selected declarations and module names in source order include `router`.


```mermaid
flowchart TD
    N0["drizzle-cube source tree"] --> N1["consumers/server-express"] --> N2["package.json"] --> N3["consumer-server-express"]
```

## Dependency boundary

Declared dependencies include `drizzle-orm`, `express`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["consumer-server-express"] --> N1["drizzle-orm"]
```

## Source coverage

This directory contains 4 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `consumers/server-express/check.mjs` · 9 matches
- `consumers/server-express/types.ts` · 2 matches

## Read the implementation

Source `drizzle-cube/consumers/server-express/types.ts:4`

```ts
import { createCubeRouter, type CorsOptions, type ExpressAdapterOptions } from 'drizzle-cube/adapters/express'
import type { SemanticLayerCompiler } from 'drizzle-cube/server'

const corsOptions: CorsOptions = { origin: ['https://app.example.com'], credentials: true }
```

Source `drizzle-cube/consumers/server-express/check.mjs:3`

```mjs
import { existsSync, readFileSync } from 'node:fs'
import { createRequire } from 'node:module'
import express from 'express'
import { drizzle } from 'drizzle-orm/sqlite-proxy'
```

Source `drizzle-cube/consumers/server-express/types.ts:9`

```ts
export function router(db: ExpressAdapterOptions['drizzle'], semanticLayer: SemanticLayerCompiler) {
  return createCubeRouter({
    drizzle: db,
    semanticLayer,
```

## Verification

Declared script names include `check`.

**Integration check.** Resolve `drizzle-orm` in the environment that builds `consumer-server-express`. Record the version before comparing results across deployments.

## Continue

[drizzle-cube](00-overview.md) · [Local index](README.md) · [Next chapter](04-consumer-server-only.md)
