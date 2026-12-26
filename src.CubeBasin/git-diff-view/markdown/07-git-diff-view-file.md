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
