# @git-diff-view/shiki

@git-diff-view/shiki

Source `git-diff-view/packages/shiki/package.json:1`. This page covers `packages/shiki` at `052e94147a04`.

## Where the code lives

`packages/shiki/src/index.ts`, `packages/shiki/src/lang.ts`.

Selected declarations and module names in source order include `DiffHighlighter`, `highlighterReady`, `getDiffViewHighlighter`, `versions`, `DiffHighlighterLang`, `_getAST`.


```mermaid
flowchart TD
    N0["git-diff-view source tree"] --> N1["packages/shiki"] --> N2["package.json"] --> N3["@git-diff-view/shiki"]
```

## Dependency boundary

Other manifests here that declare this name include `react-example`.

Declared dependencies include `@types/hast`, `shiki`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["react-example"] --> N1["@git-diff-view/shiki"] --> N2["@types/hast"]
```

## Read the implementation

Source `git-diff-view/packages/shiki/src/index.ts:1`

```ts
import { processAST } from "@git-diff-view/utils";
import { createHighlighter } from "shiki";
import { createJavaScriptRegexEngine } from "shiki/engine/javascript";
```

Source `git-diff-view/packages/shiki/src/index.ts:5`

```ts
import type { _getAST } from "./lang";
import type { DiffAST, SyntaxLine } from "@git-diff-view/utils";
import type { BundledLanguage } from "shiki";
```

Source `git-diff-view/packages/shiki/src/index.ts:11`

```ts
export type DiffHighlighter = {
  name: string;
  type: "class" | "style" | string;
  maxLineToIgnoreSyntax: number;
```

## Verification

Declared script names include `gen:type`.

**Change impact.** Check the contract in `react-example` when changing `@git-diff-view/shiki`. A package test can pass while its caller still expects the earlier interface.

## Continue

[git-diff-view](00-overview.md) · [Local index](README.md) · [Next chapter](13-git-diff-view-solid.md)
