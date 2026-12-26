# @git-diff-view/lowlight

@git-diff-view/lowlight

Source `git-diff-view/packages/lowlight/package.json:1`. This page covers `packages/lowlight` at `052e94147a04`.

## Where the code lives

`packages/lowlight/index.js`, `packages/lowlight/src/index.ts`, `packages/lowlight/src/lang.ts`.

Selected declarations and module names in source order include `DiffHighlighter`, `versions`, `highlighter`, `DiffHighlighterLang`, `_getAST`.


```mermaid
flowchart TD
    N0["git-diff-view source tree"] --> N1["packages/lowlight"] --> N2["package.json"] --> N3["@git-diff-view/lowlight"]
```

## Dependency boundary

Other manifests here that declare this name include `@git-diff-view/core`.

Declared dependencies include `@types/hast`, `highlight.js`, `lowlight`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@git-diff-view/core"] --> N1["@git-diff-view/lowlight"] --> N2["@types/hast"]
```

## Read the implementation

Source `git-diff-view/packages/lowlight/src/index.ts:1`

```ts
import { processAST } from "@git-diff-view/utils";
import { createLowlight, all } from "lowlight";

import type { _getAST } from "./lang";
```

Source `git-diff-view/packages/lowlight/src/lang.ts:1`

```ts
import type { DiffAST } from "@git-diff-view/utils";

export type DiffHighlighterLang =
  | "arduino"
```

Source `git-diff-view/packages/lowlight/src/index.ts:5`

```ts
import type { DiffAST, SyntaxLine } from "@git-diff-view/utils";

const lowlight = createLowlight(all);
```

## Verification

Declared script names include `gen:type`.

**Change impact.** Check the contract in `@git-diff-view/core` when changing `@git-diff-view/lowlight`. A package test can pass while its caller still expects the earlier interface.

## Continue

[git-diff-view](00-overview.md) · [Local index](README.md) · [Next chapter](10-git-diff-view-lynx.md)
