# @git-diff-view/lynx

ReactLynx DiffView for Lynx (wrap-first Split/Unified)

Source `git-diff-view/packages/lynx/package.json:1`. This page covers `packages/lynx` at `052e94147a04`.

## Where the code lives

`packages/lynx/index.js`, `packages/lynx/src/index.ts`, `packages/lynx/postcss.config.js`, `packages/lynx/tailwind.config.js`, `packages/lynx/src/theme.ts`, `packages/lynx/src/highlightColor.ts`.

Selected declarations and module names in source order include `LynxThemeName`, `DiffSurface`, `themeClassName`, `surfaceClass`, `contentSurface`, `lineNumberSurface`, `joinClass`, `GitHubLight`, `GitHubDark`, `DiffHighlighterLang`, `DiffHighlighter`, `highlighter`, `versions`.


```mermaid
flowchart TD
    N0["git-diff-view source tree"] --> N1["packages/lynx"] --> N2["package.json"] --> N3["@git-diff-view/lynx"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@git-diff-view/core`.

Other manifests here that declare this name include `lynx-example`.

Declared dependencies include `@git-diff-view/core`, `reactivity-store`, `use-sync-external-store`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["lynx-example"] --> N1["@git-diff-view/lynx"] --> N2["@git-diff-view/core"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [git-diff-view / @git-diff-view/core](05-git-diff-view-core.md) · `dependencies` · `^0.1.8`

### Manifests that reference this package

- [git-diff-view / git-diff-view](02-git-diff-view.md) · `devDependencies` · `workspace:*`
- [git-diff-view / lynx-example](17-lynx-example.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 34 tracked paths outside nested package directories. The index found declarations in 24. The following files have the most matches. Counts include fields and test helpers.

- `packages/lynx/src/components/DiffView.tsx` · 28 matches
- `packages/lynx/src/components/DiffContent.tsx` · 22 matches
- `packages/lynx/index.d.ts` · 20 matches
- `packages/lynx/src/components/styleUtils.ts` · 19 matches

## Read the implementation

Source `git-diff-view/packages/lynx/src/index.ts:1`

```ts
export * from "./components/DiffView";

export * from "@git-diff-view/core";
```

Source `git-diff-view/packages/lynx/tailwind.config.js:1`

```js
const { createLynxPreset } = require("@lynx-js/tailwind-preset");

/** @type {import('tailwindcss').Config} */
module.exports = {
```

Source `git-diff-view/packages/lynx/src/theme.ts:6`

```ts
export type LynxThemeName = "light" | "dark";

export type DiffSurface =
  | "add"
```

## Verification

Declared script names include `gen:type`, `gen:css`.

**Change impact.** Check the contract in `lynx-example` when changing `@git-diff-view/lynx`. A package test can pass while its caller still expects the earlier interface.

## Continue

[git-diff-view](00-overview.md) · [Local index](README.md) · [Next chapter](11-git-diff-view-react.md)
