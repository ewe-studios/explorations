# @git-diff-view/svelte

Connects the diff model to the svelte rendering environment.

Source `git-diff-view/packages/svelte/package.json:1`. This page covers `packages/svelte` at `052e94147a04`.

## Where the code lives

`packages/svelte/src/worker.ts`, `packages/svelte/src/lib/index.ts`, `packages/svelte/src/lib/components/index.ts`, `packages/svelte/vite.config.ts`, `packages/svelte/eslint.config.js`, `packages/svelte/svelte.config.js`.

Selected declarations and module names in source order include `MessageData`, `DiffViewProps`, `DiffViewWithMultiSelectProps`, `DiffViewWithMultiSelectRef`, `a`, `b`, `c`, `d`, `e`, `f`.


```mermaid
flowchart TD
    N0["git-diff-view source tree"] --> N1["packages/svelte"] --> N2["package.json"] --> N3["@git-diff-view/svelte"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@git-diff-view/core`.

Declared dependencies include `@git-diff-view/core`, `@types/hast`, `highlight.js`, `lowlight`, `fast-diff`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@git-diff-view/svelte"] --> N1["@git-diff-view/core"]
```

## Read the implementation

Source `git-diff-view/packages/svelte/src/worker.ts:1`

```ts
import { DiffFile } from '@git-diff-view/core';

import type { DiffViewProps } from '@git-diff-view/svelte';
```

Source `git-diff-view/packages/svelte/src/lib/index.ts:2`

```ts
export * from './components/index.js';

export * from '@git-diff-view/core';
```

Source `git-diff-view/packages/svelte/src/lib/components/index.ts:1`

```ts
import {
	_cacheMap,
	DiffFile,
	SplitSide,
```

## Verification

Declared script names include `dev`, `build`, `preview`, `check`, `check:watch`, `format`, `lint`, `gen:css1`, `gen:css2`, `gen:css`.

**Integration check.** Resolve `@git-diff-view/core` in the environment that builds `@git-diff-view/svelte`. Record the version before comparing results across deployments.

## Continue

[git-diff-view](00-overview.md) · [Local index](README.md) · [Next chapter](15-git-diff-view-utils.md)
