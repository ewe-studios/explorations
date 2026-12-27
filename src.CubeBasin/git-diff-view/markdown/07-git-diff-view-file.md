# @git-diff-view/file

@git-diff-view/file

Source `git-diff-view/packages/file/package.json:1`. This page covers `packages/file` at `052e94147a04`.

## Where the code lives

`packages/file/index.js`, `packages/file/src/index.ts`.

Selected declarations and module names in source order include `generateDiffFile`.


```mermaid
flowchart TD
    N0["git-diff-view source tree"] --> N1["packages/file"] --> N2["package.json"] --> N3["@git-diff-view/file"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@git-diff-view/core`.

Other manifests here that declare this name include `react-example`.

Declared dependencies include `@git-diff-view/core`, `diff`, `highlight.js`, `lowlight`, `fast-diff`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["react-example"] --> N1["@git-diff-view/file"] --> N2["@git-diff-view/core"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [git-diff-view / @git-diff-view/core](05-git-diff-view-core.md) · `dependencies` · `^0.1.8`

### Manifests that reference this package

- [git-diff-view / git-diff-view](02-git-diff-view.md) · `devDependencies` · `workspace:*`
- [git-diff-view / react-example](20-react-example.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 7 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `packages/file/index.d.ts` · 130 matches
- `packages/file/src/index.ts` · 1 matches

## Read the implementation

Source `git-diff-view/packages/file/src/index.ts:1`

```ts
import { DiffFile, _cacheMap } from "@git-diff-view/core";
import { createTwoFilesPatch, type CreatePatchOptionsNonabortable } from "diff";

import type { DiffHighlighterLang } from "@git-diff-view/core";
```

Source `git-diff-view/packages/file/src/index.ts:8`

```ts
export function generateDiffFile(
  oldFileName: string,
  oldFileContent: string,
  newFileName: string,
```

Source `git-diff-view/packages/file/src/index.ts:18`

```ts
export function generateDiffFile(
  oldFileName: string,
  oldFileContent: string,
  newFileName: string,
```

## Verification

Declared script names include `gen:type`.

**Change impact.** Check the contract in `react-example` when changing `@git-diff-view/file`. A package test can pass while its caller still expects the earlier interface.

## Continue

[git-diff-view](00-overview.md) · [Local index](README.md) · [Next chapter](08-git-diff-view-lezer.md)
