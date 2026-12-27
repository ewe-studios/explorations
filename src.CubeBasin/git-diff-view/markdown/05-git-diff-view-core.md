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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [git-diff-view / @git-diff-view/lowlight](09-git-diff-view-lowlight.md) · `dependencies` · `^0.1.8`

### Manifests that reference this package

- [git-diff-view / @git-diff-view/cli](04-git-diff-view-cli.md) · `dependencies` · `^0.1.8`
- [git-diff-view / @git-diff-view/file](07-git-diff-view-file.md) · `dependencies` · `^0.1.8`
- [git-diff-view / @git-diff-view/lynx](10-git-diff-view-lynx.md) · `dependencies` · `^0.1.8`
- [git-diff-view / @git-diff-view/react](11-git-diff-view-react.md) · `dependencies` · `^0.1.8`
- [git-diff-view / @git-diff-view/solid](13-git-diff-view-solid.md) · `dependencies` · `^0.1.8`
- [git-diff-view / @git-diff-view/svelte](14-git-diff-view-svelte.md) · `dependencies` · `^0.1.8`
- [git-diff-view / @git-diff-view/vue](16-git-diff-view-vue.md) · `dependencies` · `^0.1.8`
- [git-diff-view / git-diff-view](02-git-diff-view.md) · `devDependencies` · `workspace:*`
- [git-diff-view / next-app-example](18-next-app-example.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 29 tracked paths outside nested package directories. The index found declarations in 21. The following files have the most matches. Counts include fields and test helpers.

- `packages/core/src/diff-file.ts` · 176 matches
- `packages/core/index.d.ts` · 144 matches
- `packages/core/src/file.ts` · 31 matches
- `packages/core/src/multiSelect/types.ts` · 30 matches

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
