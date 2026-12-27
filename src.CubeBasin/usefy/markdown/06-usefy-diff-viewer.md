# @usefy/diff-viewer

Text diff viewer for React — hand-written linear-space Myers engine with word-level intra-line highlighting, hunk collapsing, and a zero-dependency headless core

Source `usefy/packages/diff-viewer/package.json:1`. This page covers `packages/diff-viewer` at `aad13425f300`.

## Where the code lives

`packages/diff-viewer/src/index.ts`, `packages/diff-viewer/tsup.config.ts`, `packages/diff-viewer/vitest.setup.ts`, `packages/diff-viewer/vitest.config.ts`, `packages/diff-viewer/src/types.ts`, `packages/diff-viewer/src/headless.ts`.

Selected declarations and module names in source order include `DiffLineType`, `DiffSegment`, `DiffLine`, `DiffHunk`, `DiffStats`, `DiffTruncationReason`, `DiffResult`, `IgnoreWhitespace`, `NormalizeOptions`, `HunkOptions`, `DiffOptions`, `ResolvedDiffOptions`, `DEFAULT_CONTEXT`, `DEFAULT_COLLAPSE_THRESHOLD`, `DEFAULT_EXPAND_STEP`, `DEFAULT_IGNORE_WHITESPACE`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/diff-viewer"] --> N2["package.json"] --> N3["@usefy/diff-viewer"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/web`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/diff-viewer"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/web](04-usefy-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 36 tracked paths outside nested package directories. The index found declarations in 19. The following files have the most matches. Counts include fields and test helpers.

- `packages/diff-viewer/src/types.ts` · 70 matches
- `packages/diff-viewer/src/DiffViewer.tsx` · 36 matches
- `packages/diff-viewer/src/components/Row.tsx` · 28 matches
- `packages/diff-viewer/src/diff/myers.ts` · 22 matches

## Read the implementation

Source `usefy/packages/diff-viewer/src/index.ts:22`

```ts
export { DiffViewer } from "./DiffViewer";
export type { DiffViewerClassNames, DiffViewerLabels, DiffViewerProps } from "./DiffViewer";
export type { RenderContent } from "./components/Row";
```

Source `usefy/packages/diff-viewer/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";
import postcss from "postcss";
import autoprefixer from "autoprefixer";
import * as sass from "sass";
```

Source `usefy/packages/diff-viewer/vitest.setup.ts:1`

```ts
import { afterEach, vi } from "vitest";

// The Phase 1 suite is pure (no DOM, no timers, no globals), so this setup
// stays minimal. It only guarantees spies don't leak between tests when
```

## Verification

Start with `packages/diff-viewer/src/DiffViewer.test.tsx`, `packages/diff-viewer/src/components/useVirtualRows.test.ts`, `packages/diff-viewer/src/diff/computeDiff.test.ts`, `packages/diff-viewer/src/diff/guardOrder.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `size`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/diff-viewer`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](07-usefy-hooks.md)
