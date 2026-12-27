# @git-diff-view/react

@git-diff-view/react

Source `git-diff-view/packages/react/package.json:1`. This page covers `packages/react` at `052e94147a04`.

## Where the code lives

`packages/react/index.js`, `packages/react/src/index.ts`, `packages/react/postcss.config.js`, `packages/react/tailwind.config.js`, `packages/react/src/components/tools.ts`, `packages/react/src/hooks/useDomWidth.ts`.

Selected declarations and module names in source order include `createDiffConfigStore`, `createDiffWidgetStore`, `ObserveElement`, `useDomWidth`, `useIsMounted`, `useTextWidth`, `useSafeLayout`, `useSyncHeight`, `DiffViewProps`, `DiffView`, `version`.


```mermaid
flowchart TD
    N0["git-diff-view source tree"] --> N1["packages/react"] --> N2["package.json"] --> N3["@git-diff-view/react"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@git-diff-view/core`.

Other manifests here that declare this name include `next-app-example`, `next-page-example`, `react-example`.

Declared dependencies include `@git-diff-view/core`, `@types/hast`, `fast-diff`, `highlight.js`, `lowlight`, `reactivity-store`, `use-sync-external-store`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["next-app-example"] --> N1["@git-diff-view/react"] --> N2["@git-diff-view/core"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [git-diff-view / @git-diff-view/core](05-git-diff-view-core.md) · `dependencies` · `^0.1.8`

### Manifests that reference this package

- [git-diff-view / git-diff-view](02-git-diff-view.md) · `devDependencies` · `workspace:*`
- [git-diff-view / next-app-example](18-next-app-example.md) · `dependencies` · `workspace:*`
- [git-diff-view / next-page-example](19-next-page-example.md) · `dependencies` · `workspace:*`
- [git-diff-view / react-example](20-react-example.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 59 tracked paths outside nested package directories. The index found declarations in 47. The following files have the most matches. Counts include fields and test helpers.

- `packages/react/index.d.ts` · 147 matches
- `packages/react/src/components/DiffView.tsx` · 28 matches
- `packages/react/src/components/DiffViewWithMultiSelect.tsx` · 17 matches
- `packages/react/src/components/DiffContent.tsx` · 6 matches

## Read the implementation

Source `git-diff-view/packages/react/src/index.ts:1`

```ts
export * from "./components/DiffView";
export * from "./components/DiffViewWithMultiSelect";

export * from "@git-diff-view/core";
```

Source `git-diff-view/packages/react/postcss.config.js:1`

```js
const { resolve } = require("path");

module.exports = {
  plugins: {
```

Source `git-diff-view/packages/react/src/components/tools.ts:1`

```ts
import { createStore, ref } from "reactivity-store";

import type { DiffModeEnum, DiffViewProps, SplitSide } from "./DiffView";
import type { RefObject } from "react";
```

## Verification

Declared script names include `gen:type`, `gen:css1`, `gen:css2`, `gen:css`.

**Change impact.** Check the contract in `next-app-example` when changing `@git-diff-view/react`. A package test can pass while its caller still expects the earlier interface.

## Continue

[git-diff-view](00-overview.md) · [Local index](README.md) · [Next chapter](12-git-diff-view-shiki.md)
