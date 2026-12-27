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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [git-diff-view / git-diff-view](02-git-diff-view.md) · `devDependencies` · `workspace:*`
- [git-diff-view / react-example](20-react-example.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 8 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `packages/shiki/index.d.ts` · 27 matches
- `packages/shiki/src/index.ts` · 26 matches
- `packages/shiki/src/lang.ts` · 2 matches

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
