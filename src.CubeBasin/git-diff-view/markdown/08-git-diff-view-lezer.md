# @git-diff-view/lezer

@git-diff-view/lezer

Source `git-diff-view/packages/lezer/package.json:1`. This page covers `packages/lezer` at `052e94147a04`.

## Where the code lives

`packages/lezer/src/index.ts`, `packages/lezer/src/hast.ts`, `packages/lezer/src/lang.ts`, `packages/lezer/src/theme.ts`, `packages/lezer/src/parsers.ts`.

Selected declarations and module names in source order include `DiffHighlighter`, `GetDiffViewHighlighterOptions`, `registerLanguage`, `getDiffViewHighlighter`, `versions`, `treeToHast`, `DiffHighlighterLang`, `_getAST`, `ThemeColor`, `TokenColorRule`, `defaultTokenColors`, `createCssVarHighlighter`, `mergeTokenColors`, `getTokenColors`, `getCssVarHighlighter`, `setTokenColors`.


```mermaid
flowchart TD
    N0["git-diff-view source tree"] --> N1["packages/lezer"] --> N2["package.json"] --> N3["@git-diff-view/lezer"]
```

## Dependency boundary

Other manifests here that declare this name include `lynx-example`, `react-example`.

Declared dependencies include `@lezer/common`, `@lezer/cpp`, `@lezer/css`, `@lezer/go`, `@lezer/highlight`, `@lezer/html`, `@lezer/java`, `@lezer/javascript`, `@lezer/json`, `@lezer/markdown`, `@lezer/php`, `@lezer/python`, `@lezer/rust`, `@lezer/sass`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["lynx-example"] --> N1["@git-diff-view/lezer"] --> N2["@lezer/common"]
```

## Read the implementation

Source `git-diff-view/packages/lezer/src/index.ts:1`

```ts
import { processAST } from "@git-diff-view/utils";

import { treeToHast } from "./hast";
import { createLanguageRegistry, defaultLanguages } from "./parsers";
```

Source `git-diff-view/packages/lezer/src/index.ts:5`

```ts
import { resetTokenColors, setTokenColors } from "./theme";

import type { _getAST } from "./lang";
import type { LezerLanguage, LezerLanguageName } from "./parsers";
```

Source `git-diff-view/packages/lezer/src/index.ts:9`

```ts
import type { TokenColorRule } from "./theme";
import type { DiffAST, SyntaxLine } from "@git-diff-view/utils";

export type DiffHighlighter = {
```

## Verification

Declared script names include `gen:type`.

**Change impact.** Check the contract in `lynx-example` when changing `@git-diff-view/lezer`. A package test can pass while its caller still expects the earlier interface.

## Continue

[git-diff-view](00-overview.md) · [Local index](README.md) · [Next chapter](09-git-diff-view-lowlight.md)
