# @usefy/use-measure

A React hook that reactively reports an element's bounds (x, y, width, height, top, right, bottom, left) via ResizeObserver

Source `usefy/packages/hooks/use-measure/package.json:1`. This page covers `packages/hooks/use-measure` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-measure/src/index.ts`, `packages/hooks/use-measure/tsup.config.ts`, `packages/hooks/use-measure/vitest.setup.ts`, `packages/hooks/use-measure/vitest.config.ts`, `packages/hooks/use-measure/src/types.ts`, `packages/hooks/use-measure/src/utils.ts`.

Selected declarations and module names in source order include `Bounds`, `UseMeasureRef`, `UseMeasureReturn`, `EMPTY_BOUNDS`, `rectToBounds`, `areBoundsEqual`, `useMeasure`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-measure"] --> N2["package.json"] --> N3["@usefy/use-measure"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-resize-observer`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.

Declared dependencies include `@usefy/use-resize-observer`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-measure"] --> N2["@usefy/use-resize-observer"]
```

## Read the implementation

Source `usefy/packages/hooks/use-measure/src/index.ts:1`

```ts
export { useMeasure } from "./useMeasure";
export type { Bounds, UseMeasureRef, UseMeasureReturn } from "./types";
// `EMPTY_BOUNDS` is the public SSR/initial sentinel; `rectToBounds` and
// `areBoundsEqual` stay internal (imported directly from ./utils) — they are
```

Source `usefy/packages/hooks/use-measure/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-measure/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-measure/src/useMeasure.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `test:coverage`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-measure`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](52-usefy-use-media-query.md)
