# @lastlight/dashboard

Displays sessions, execution status and phase history.

Source `lastlight/apps/server/dashboard/package.json:1`. This page covers `apps/server/dashboard` at `d3fc2143434c`.

## Where the code lives

`apps/server/dashboard/src/main.tsx`, `apps/server/dashboard/src/timeline/index.ts`, `apps/server/dashboard/vite.config.ts`, `apps/server/dashboard/vitest.config.ts`, `apps/server/dashboard/postcss.config.js`, `apps/server/dashboard/src/api.ts`.

Selected declarations and module names in source order include `Session`, `Message`, `Execution`, `PhaseHistoryEntry`, `ConfigBundle`, `MeRepos`, `ManagedRepos`, `WhenEmpty`, `RepoEntry`, `OverlayAssetType`, `OverlayAsset`, `OverridesBundle`, `ConfigSource`, `RepoConfigWarning`, `RepoConfigPolicy`, `RepoMergedConfig`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["apps/server/dashboard"] --> N2["package.json"] --> N3["@lastlight/dashboard"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `agentic-pi`.

Declared dependencies include `@fontsource-variable/inter`, `@fontsource-variable/jetbrains-mono`, `@mdxeditor/editor`, `@xyflow/react`, `agentic-pi`, `ansi-to-html`, `clsx`, `dompurify`, `elkjs`, `lucide-react`, `marked`, `openworkflow-graph`, `prismjs`, `react`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@lastlight/dashboard"] --> N1["@fontsource-variable/inter"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [lastlight / agentic-pi](07-agentic-pi.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 136 tracked paths outside nested package directories. The index found declarations in 113. The following files have the most matches. Counts include fields and test helpers.

- `apps/server/dashboard/src/api.ts` · 626 matches
- `apps/server/dashboard/src/components/WorkflowList.tsx` · 64 matches
- `apps/server/dashboard/src/components/board/stageDrop.ts` · 36 matches
- `apps/server/dashboard/src/lib/session-auth.ts` · 35 matches

## Read the implementation

Source `lastlight/apps/server/dashboard/src/main.tsx:1`

```tsx
import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App";
import { ThemeProvider } from "./hooks/useTheme";
```

Source `lastlight/apps/server/dashboard/src/timeline/index.ts:1`

```ts
export * from "./types";
export { processMessages } from "./processor";
export { renderMarkdown } from "./markdown";
```

Source `lastlight/apps/server/dashboard/vite.config.ts:1`

```ts
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

const API_PORT = process.env.PORT ?? "8644";
```

## Verification

Start with `apps/server/dashboard/tests/actorChip.test.ts`, `apps/server/dashboard/tests/artifactKind.test.ts`, `apps/server/dashboard/tests/artifactMarkdownEditor.test.ts`, `apps/server/dashboard/tests/assistantChips.test.ts`.

Declared script names include `dev`, `build`, `preview`, `typecheck`, `test`, `test:watch`.

**Integration check.** Resolve `@fontsource-variable/inter` in the environment that builds `@lastlight/dashboard`. Record the version before comparing results across deployments.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](14-daterange.md)
