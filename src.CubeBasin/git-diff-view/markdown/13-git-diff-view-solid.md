# @git-diff-view/solid

@git-diff-view/solid

Source `git-diff-view/packages/solid/package.json:1`. This page covers `packages/solid` at `052e94147a04`.

## Where the code lives

`packages/solid/src/index.ts`, `packages/solid/src/hooks/index.ts`, `packages/solid/vite.config.ts`, `packages/solid/postcss.config.js`, `packages/solid/tailwind.config.js`, `packages/solid/src/hooks/useId.ts`.

Selected declarations and module names in source order include `useId`, `useDom`, `useMode`, `generateHook`, `createDiffConfigStore`, `ObserveElement`, `useDomWidth`, `useFontSize`, `useIsMounted`, `useTextWidth`.


```mermaid
flowchart TD
    N0["git-diff-view source tree"] --> N1["packages/solid"] --> N2["package.json"] --> N3["@git-diff-view/solid"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@git-diff-view/core`.

Declared dependencies include `@git-diff-view/core`, `@types/hast`, `highlight.js`, `lowlight`, `fast-diff`, `reactivity-store`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@git-diff-view/solid"] --> N1["@git-diff-view/core"]
```

## Read the implementation

Source `git-diff-view/packages/solid/src/index.ts:1`

```ts
export * from "./components/DiffView";
export * from "./components/DiffViewWithMultiSelect";

export * from "@git-diff-view/core";
```

Source `git-diff-view/packages/solid/src/hooks/index.ts:1`

```ts
export * from "./useEnableWrap";
export * from "./useFontSize";
export * from "./useIsMounted";
export * from "./useTextWidth";
```

Source `git-diff-view/packages/solid/vite.config.ts:1`

```ts
import * as path from "path";
import { defineConfig } from "vite";
import dts from "vite-plugin-dts";
import solidPlugin from "vite-plugin-solid";
```

## Verification

Declared script names include `build`, `gen:type`, `gen:css1`, `gen:css2`, `gen:css`.

**Integration check.** Resolve `@git-diff-view/core` in the environment that builds `@git-diff-view/solid`. Record the version before comparing results across deployments.

## Continue

[git-diff-view](00-overview.md) · [Local index](README.md) · [Next chapter](14-git-diff-view-svelte.md)
