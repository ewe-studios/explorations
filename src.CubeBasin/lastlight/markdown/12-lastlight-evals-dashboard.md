# @lastlight/evals-dashboard

Presents model evaluation checks and review traces.

Source `lastlight/apps/evals/dashboard/package.json:1`. This page covers `apps/evals/dashboard` at `d3fc2143434c`.

## Where the code lives

`apps/evals/dashboard/src/main.tsx`, `apps/evals/dashboard/src/timeline/index.ts`, `apps/evals/dashboard/vite.config.ts`, `apps/evals/dashboard/vitest.config.ts`, `apps/evals/dashboard/postcss.config.js`, `apps/evals/dashboard/src/App.tsx`.

Selected declarations and module names in source order include `App`, `ReviewTrace`, `Check`, `ModelSummary`, `PendingCase`, `RunType`, `CoreProvenance`, `RepeatMeta`, `RunMeta`, `MartianScore`, `MartianModelRank`, `MartianRanking`, `Scorecard`, `TierSummary`, `IndexRun`, `IndexTier`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["apps/evals/dashboard"] --> N2["package.json"] --> N3["@lastlight/evals-dashboard"]
```

## Dependency boundary

Declared dependencies include `@tanstack/react-query`, `ansi-to-html`, `clsx`, `dompurify`, `lucide-react`, `marked`, `prismjs`, `react`, `react-diff-view`, `react-dom`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@lastlight/evals-dashboard"] --> N1["@tanstack/react-query"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [lastlight / lastlight-core](05-lastlight-core.md) · `devDependencies` · `workspace:*`

## Source coverage

This directory contains 78 tracked paths outside nested package directories. The index found declarations in 64. The following files have the most matches. Counts include fields and test helpers.

- `apps/evals/dashboard/src/types.ts` · 112 matches
- `apps/evals/dashboard/src/lib/pipelineArtifacts.ts` · 100 matches
- `apps/evals/dashboard/src/components/MicroSurvey.tsx` · 44 matches
- `apps/evals/dashboard/src/lib/repeats.ts` · 40 matches

## Read the implementation

Source `lastlight/apps/evals/dashboard/src/main.tsx:1`

```tsx
import React from "react";
import { createRoot } from "react-dom/client";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
```

Source `lastlight/apps/evals/dashboard/src/timeline/index.ts:1`

```ts
export * from "./types";
export { processMessages } from "./processor";
export { renderMarkdown } from "./markdown";
```

Source `lastlight/apps/evals/dashboard/vite.config.ts:1`

```ts
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// The dashboard is served at the server root (`/`), and during `npm run dev` it
```

## Verification

Start with `apps/evals/dashboard/src/lib/format.test.ts`, `apps/evals/dashboard/src/lib/pipelineArtifacts.test.ts`, `apps/evals/dashboard/src/lib/recentRuns.test.ts`, `apps/evals/dashboard/src/lib/repeats.test.ts`.

Declared script names include `dev`, `build`, `typecheck`, `test`, `preview`.

**Integration check.** Resolve `@tanstack/react-query` in the environment that builds `@lastlight/evals-dashboard`. Record the version before comparing results across deployments.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](13-lastlight-dashboard.md)
