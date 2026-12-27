# solid-example

Demonstrates the viewer in the solid example application.

Source `git-diff-view/ui/solid-example/package.json:1`. This page covers `ui/solid-example` at `052e94147a04`.

## Where the code lives

`ui/solid-example/src/index.tsx`, `ui/solid-example/src/worker.ts`, `ui/solid-example/vite.config.ts`, `ui/solid-example/postcss.config.js`, `ui/solid-example/tailwind.config.js`, `ui/solid-example/src/App.tsx`.

Selected declarations and module names in source order include `MessageData`, `a`, `b`, `c`, `d`, `e`, `f`.


```mermaid
flowchart TD
    N0["git-diff-view source tree"] --> N1["ui/solid-example"] --> N2["package.json"] --> N3["solid-example"]
```

## Dependency boundary

Declared dependencies include `solid-js`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["solid-example"] --> N1["solid-js"]
```

## Source coverage

This directory contains 18 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `ui/solid-example/src/worker.ts` · 6 matches
- `ui/solid-example/src/data.ts` · 6 matches
- `ui/solid-example/src/App.tsx` · 3 matches
- `ui/solid-example/src/index.tsx` · 1 matches

## Read the implementation

Source `git-diff-view/ui/solid-example/src/index.tsx:3`

```tsx
import { render } from "solid-js/web";

import "./index.css";
import "@git-diff-view/solid/styles/diff-view.css";
```

Source `git-diff-view/ui/solid-example/src/worker.ts:1`

```ts
import { DiffFile } from "@git-diff-view/core";

import type { DiffViewProps } from "@git-diff-view/solid";
```

Source `git-diff-view/ui/solid-example/vite.config.ts:2`

```ts
import { defineConfig } from "vite";
import solid from "vite-plugin-solid";

export default defineConfig({
```

## Verification

Declared script names include `dev`, `build`, `preview`.

**Integration check.** Resolve `solid-js` in the environment that builds `solid-example`. Record the version before comparing results across deployments.

## Continue

[git-diff-view](00-overview.md) · [Local index](README.md) · [Next chapter](22-vue-example.md)
