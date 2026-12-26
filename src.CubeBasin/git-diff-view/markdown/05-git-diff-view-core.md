# @git-diff-view/core

@git-diff-view/core

Source `git-diff-view/packages/core/package.json:1`. This page covers `packages/core` at `052e94147a04`.

## Where the code lives

`packages/core/index.js`, `packages/core/src/index.ts`, `packages/core/src/parse/index.ts`, `packages/core/src/multiSelect/index.ts`, `packages/core/src/file.ts`, `packages/core/src/cache.ts`.

Selected declarations and module names in source order include `versions`, `File`, `getFile`, `_cacheMap`, `disableCache`, `Cache`, `getCurrentComposeLength`, `changeDefaultComposeLength`, `resetDefaultComposeLength`, `SplitLineItem`, `UnifiedLineItem`, `DiffLineItem`, `DiffHunkItem`, `DiffFile`.


```mermaid
flowchart TD
    N0["git-diff-view source tree"] --> N1["packages/core"] --> N2["package.json"] --> N3["@git-diff-view/core"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@git-diff-view/lowlight`.

Other manifests here that declare this name include `@git-diff-view/cli`, `@git-diff-view/file`, `@git-diff-view/lynx`, `@git-diff-view/react`, `@git-diff-view/solid`, `@git-diff-view/svelte`, `@git-diff-view/vue`, `next-app-example`.

Declared dependencies include `@git-diff-view/lowlight`, `highlight.js`, `lowlight`, `fast-diff`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@git-diff-view/cli"] --> N1["@git-diff-view/core"] --> N2["@git-diff-view/lowlight"]
```

## Read the implementation

Source `git-diff-view/packages/core/src/index.ts:1`

```ts
export * from "./parse";
export * from "./file";
export * from "./diff-file";
export * from "./escape-html";
```

Source `git-diff-view/packages/core/src/parse/index.ts:1`

```ts
export * from "./raw-diff";
export * from "./change-range";
export * from "./diff-line";
export * from "./diff-tool";
```

Source `git-diff-view/packages/core/src/multiSelect/index.ts:1`

```ts
export * from "./types";
export * from "./dom";
export * from "./visual";
export * from "./data";
```

## Verification

Declared script names include `gen:type`.

**Change impact.** Check the contract in `@git-diff-view/cli` when changing `@git-diff-view/core`. A package test can pass while its caller still expects the earlier interface.

## Continue

[git-diff-view](00-overview.md) · [Local index](README.md) · [Next chapter](06-git-diff-view-dom.md)
