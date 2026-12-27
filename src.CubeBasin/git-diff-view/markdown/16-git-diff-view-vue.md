# @git-diff-view/vue

@git-diff-view/vue

Source `git-diff-view/packages/vue/package.json:1`. This page covers `packages/vue` at `052e94147a04`.

## Where the code lives

`packages/vue/src/index.ts`, `packages/vue/src/context/index.ts`, `packages/vue/vite.config.ts`, `packages/vue/postcss.config.js`, `packages/vue/tailwind.config.js`, `packages/vue/src/context/inject.ts`.

Selected declarations and module names in source order include `useId`, `useDom`, `useMode`, `useIsMounted`, `useFontSize`, `useEnableWrap`, `useEnableHighlight`, `useEnableAddWidget`, `useExtendData`, `useOnAddWidgetClick`, `useSlots`, `useWidget`, `useSetWidget`.


```mermaid
flowchart TD
    N0["git-diff-view source tree"] --> N1["packages/vue"] --> N2["package.json"] --> N3["@git-diff-view/vue"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@git-diff-view/core`.

Other manifests here that declare this name include `react-example`, `vue-example`, `vue-ssr-example`.

Declared dependencies include `@git-diff-view/core`, `@types/hast`, `highlight.js`, `lowlight`, `fast-diff`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["react-example"] --> N1["@git-diff-view/vue"] --> N2["@git-diff-view/core"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [git-diff-view / @git-diff-view/core](05-git-diff-view-core.md) · `dependencies` · `^0.1.8`

### Manifests that reference this package

- [git-diff-view / git-diff-view](02-git-diff-view.md) · `devDependencies` · `workspace:*`
- [git-diff-view / react-example](20-react-example.md) · `dependencies` · `workspace:*`
- [git-diff-view / vue-example](22-vue-example.md) · `dependencies` · `workspace:*`
- [git-diff-view / vue-ssr-example](23-vue-ssr-example.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 47 tracked paths outside nested package directories. The index found declarations in 32. The following files have the most matches. Counts include fields and test helpers.

- `packages/vue/index.d.ts` · 151 matches
- `packages/vue/src/components/DiffView.tsx` · 17 matches
- `packages/vue/src/context/provider.ts` · 13 matches
- `packages/vue/src/context/inject.ts` · 13 matches

## Read the implementation

Source `git-diff-view/packages/vue/src/index.ts:1`

```ts
export * from "./components/DiffView";
export * from "./components/DiffViewWithMultiSelect";

export * from "@git-diff-view/core";
```

Source `git-diff-view/packages/vue/vite.config.ts:1`

```ts
import vue from "@vitejs/plugin-vue";
import vueJsx from "@vitejs/plugin-vue-jsx";
import * as path from "path";
import { defineConfig } from "vite";
```

Source `git-diff-view/packages/vue/postcss.config.js:1`

```js
export default {
  plugins: {
    "postcss-import": {},
    tailwindcss: { config: "./tailwind.config.js" },
```

## Verification

Declared script names include `build`, `gen:css1`, `gen:css2`, `gen:css`, `gen:type`.

**Change impact.** Check the contract in `react-example` when changing `@git-diff-view/vue`. A package test can pass while its caller still expects the earlier interface.

## Continue

[git-diff-view](00-overview.md) · [Local index](README.md) · [Next chapter](17-lynx-example.md)
