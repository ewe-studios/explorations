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
