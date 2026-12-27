# consumer-vite-runtime

Exercises the published library from a separate consumer environment. Check its dependency list when a build succeeds inside the library but fails in consumer-vite-runtime.

Source `drizzle-cube/consumers/vite-runtime/package.json:1`. This page covers `consumers/vite-runtime` at `66e9366bb507`.

## Where the code lives

`consumers/vite-runtime/src/main.tsx`, `consumers/vite-runtime/check.mjs`, `consumers/vite-runtime/vite.config.mjs`, `consumers/vite-runtime/src/Dashboard.tsx`.

Selected declarations and module names in source order include `CHART_TYPES`, `Dashboard`.


```mermaid
flowchart TD
    N0["drizzle-cube source tree"] --> N1["consumers/vite-runtime"] --> N2["package.json"] --> N3["consumer-vite-runtime"]
```

## Dependency boundary

Declared dependencies include `react`, `react-dom`, `recharts`, `@nivo/heatmap`, `@xyflow/react`, `elkjs`, `exceljs`, `modern-screenshot`, `react-grid-layout`, `react-is`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["consumer-vite-runtime"] --> N1["react"]
```

## Source coverage

This directory contains 6 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `consumers/vite-runtime/check.mjs` · 12 matches
- `consumers/vite-runtime/src/Dashboard.tsx` · 4 matches
- `consumers/vite-runtime/src/main.tsx` · 1 matches

## Read the implementation

Source `drizzle-cube/consumers/vite-runtime/src/main.tsx:2`

```tsx
import { lazy, Suspense } from 'react'
import { createRoot } from 'react-dom/client'

const Dashboard = lazy(() => import('./Dashboard'))
```

Source `drizzle-cube/consumers/vite-runtime/check.mjs:5`

```mjs
import http from 'node:http'
import { readFileSync, existsSync } from 'node:fs'
import { createRequire } from 'node:module'
import { extname, join, resolve } from 'node:path'
```

Source `drizzle-cube/consumers/vite-runtime/src/Dashboard.tsx:1`

```tsx
import { CubeProvider, AnalyticsDashboard } from 'drizzle-cube/client'
import 'drizzle-cube/client/styles.css'

export const CHART_TYPES = [
```

## Verification

Declared script names include `check`.

**Integration check.** Resolve `react` in the environment that builds `consumer-vite-runtime`. Record the version before comparing results across deployments.

## Continue

[drizzle-cube](00-overview.md) · [Local index](README.md) · [Next chapter](09-consumer-webpack-full-peers.md)
