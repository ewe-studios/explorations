# @usefy/scroll-progress

Drop-in React reading-progress bar — a thin fixed bar that fills as you scroll the page or any scrollable container, zero-config, accessible, and SSR-safe

Source `usefy/packages/scroll-progress/package.json:1`. This page covers `packages/scroll-progress` at `aad13425f300`.

## Where the code lives

`packages/scroll-progress/src/index.ts`, `packages/scroll-progress/tsup.config.ts`, `packages/scroll-progress/vitest.setup.ts`, `packages/scroll-progress/vitest.config.ts`, `packages/scroll-progress/src/ScrollProgress.tsx`.

Selected declarations and module names in source order include `ScrollProgressPosition`, `ScrollProgressProps`, `DEFAULT_BAR_COLOR`, `DEFAULT_BAR_HEIGHT`, `DEFAULT_Z_INDEX`, `DEFAULT_ARIA_LABEL`, `ScrollProgress`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/scroll-progress"] --> N2["package.json"] --> N3["@usefy/scroll-progress"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-isomorphic-layout-effect`, `@usefy/use-scroll-position`, `@usefy/use-window-size`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/web`.

Declared dependencies include `@usefy/use-isomorphic-layout-effect`, `@usefy/use-scroll-position`, `@usefy/use-window-size`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/scroll-progress"] --> N2["@usefy/use-isomorphic-layout-effect"]
```

## Read the implementation

Source `usefy/packages/scroll-progress/src/index.ts:1`

```ts
export {
  ScrollProgress,
  DEFAULT_BAR_COLOR,
  DEFAULT_BAR_HEIGHT,
```

Source `usefy/packages/scroll-progress/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/scroll-progress/vitest.setup.ts:1`

```ts
import { expect, afterEach, vi } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/scroll-progress/src/ScrollProgress.test.tsx`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/scroll-progress`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](14-usefy-signature-pad.md)
