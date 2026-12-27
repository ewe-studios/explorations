# @git-diff-view/cli

@git-diff-view/cli

Source `git-diff-view/packages/cli/package.json:1`. This page covers `packages/cli` at `052e94147a04`.

## Where the code lives

`packages/cli/index.mjs`, `packages/cli/src/index.ts`, `packages/cli/gen.mjs`, `packages/cli/src/components/color.ts`, `packages/cli/src/components/tools.ts`, `packages/cli/src/hooks/useUnmount.ts`.

Selected declarations and module names in source order include `ThemeColor`, `DiffViewColorTheme`, `ResolvedDiffViewColorTheme`, `buildTheme`, `isThemeEqual`, `createDiffConfigStore`, `getCurrentLineRow`, `getStringContentWithFixedWidth`, `useUnmount`, `ScrollUnit`, `ScrollState`, `ScrollStepOptions`, `ScrollViewRef`, `ScrollViewProps`, `ScrollLineLayout`, `ScrollLayout`.


```mermaid
flowchart TD
    N0["git-diff-view source tree"] --> N1["packages/cli"] --> N2["package.json"] --> N3["@git-diff-view/cli"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@git-diff-view/core`.

Other manifests here that declare this name include `react-example`.

Declared dependencies include `@git-diff-view/core`, `@types/hast`, `chalk`, `highlight.js`, `lowlight`, `fast-diff`, `reactivity-store`, `string-width`, `use-sync-external-store`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["react-example"] --> N1["@git-diff-view/cli"] --> N2["@git-diff-view/core"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [git-diff-view / @git-diff-view/core](05-git-diff-view-core.md) · `dependencies` · `^0.1.8`

### Manifests that reference this package

- [git-diff-view / git-diff-view](02-git-diff-view.md) · `devDependencies` · `workspace:*`
- [git-diff-view / react-example](20-react-example.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 43 tracked paths outside nested package directories. The index found declarations in 34. The following files have the most matches. Counts include fields and test helpers.

- `packages/cli/index.d.ts` · 252 matches
- `packages/cli/src/components/scroll.ts` · 47 matches
- `packages/cli/src/components/diffViewScroll.ts` · 39 matches
- `packages/cli/src/components/color.ts` · 31 matches

## Read the implementation

Source `git-diff-view/packages/cli/src/index.ts:1`

```ts
export * from "./components/DiffView";

export * from "./components/CodeView";
```

Source `git-diff-view/packages/cli/gen.mjs:1`

```mjs
import fs from "fs";
import path from "path";
import { parse } from "postcss";
import process from "process";
```

Source `git-diff-view/packages/cli/src/components/color.ts:1`

```ts
export { GitHubDark, GitHubLight } from "./highlightColor";

export type ThemeColor = { light: string; dark: string };
```

## Verification

Start with `packages/cli/test/code.mjs`, `packages/cli/test/file.mjs`, `packages/cli/test/index.mjs`, `packages/cli/test/scroll/README.md`.

Declared script names include `dev`, `test:scroll`, `test:scroll:interactive`, `test:scroll:interactive:diffview`, `gen:color`, `gen:type`.

**Change impact.** Check the contract in `react-example` when changing `@git-diff-view/cli`. A package test can pass while its caller still expects the earlier interface.

## Continue

[git-diff-view](00-overview.md) · [Local index](README.md) · [Next chapter](05-git-diff-view-core.md)
