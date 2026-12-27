# drizzle-cube-help-site-starlight

The help repository publishes documentation and examples. Its Worker resolves page addresses. It does not compile a measure.

Source `drizzle-cube-help/package.json:1`. This page covers `.` at `ca6a46a77177`.

## Where the code lives

`src/worker.ts`, `astro.config.mjs`, `eslint.config.js`, `vitest.config.ts`, `vite.config.worker.ts`, `src/content.config.ts`.

Selected declarations and module names in source order include `Env`, `collections`, `SECTIONS`, `LlmsDocEntry`, `sectionKey`, `mdUrl`, `groupDocsBySection`, `formatLlmsTxt`, `GET`, `timeSeriesData`, `categoryData`, `scatterData`, `bubbleData`, `radarData`, `radialBarData`, `treemapData`.


```mermaid
flowchart TD
    N0["drizzle-cube-help source tree"] --> N1["Root"] --> N2["package.json"] --> N3["drizzle-cube-help-site-starlight"]
```

## Dependency boundary

Declared dependencies include `@astrojs/react`, `@astrojs/starlight`, `@nivo/heatmap`, `astro`, `d3`, `drizzle-cube`, `mermaid`, `react`, `react-dom`, `react-grid-layout`, `react-is`, `recharts`, `sharp`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["drizzle-cube-help-site-starlight"] --> N1["@astrojs/react"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [drizzle-cube / drizzle-cube](../../drizzle-cube/markdown/02-drizzle-cube.md) · `dependencies` · `^0.15.3`

## Source coverage

This directory contains 1628 tracked paths outside nested package directories. The index found declarations in 31. The following files have the most matches. Counts include fields and test helpers.

- `src/data/chartDemoData.ts` · 18 matches
- `src/lib/llms.ts` · 8 matches
- `scripts/sync-external-content.js` · 7 matches
- `src/data/chartDemoRegistry.ts` · 6 matches

## Read the implementation

Source `drizzle-cube-help/src/worker.ts:5`

```ts
export interface Env {
  ASSETS: AssetFetcher;
}
```

Source `drizzle-cube-help/astro.config.mjs:2`

```mjs
import { defineConfig } from "astro/config";
import starlight from "@astrojs/starlight";
import react from "@astrojs/react";
```

Source `drizzle-cube-help/eslint.config.js:1`

```js
import js from '@eslint/js';
import globals from 'globals';
import tseslint from 'typescript-eslint';
```

## Verification

Start with `src/data/chartDemoRegistry.test.ts`, `src/lib/llms.test.ts`, `src/worker.test.ts`.

Declared script names include `dev`, `start`, `build`, `preview`, `deploy`, `deploy:staging`, `sync:external`, `astro`, `lint`, `test`, `typecheck`.

**Integration check.** Resolve `@astrojs/react` in the environment that builds `drizzle-cube-help-site-starlight`. Record the version before comparing results across deployments.

## Continue

[drizzle-cube-help](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
