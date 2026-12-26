# @usefy/use-window-size

A React hook for tracking the browser window size with debounce/throttle and SSR support

Source `usefy/packages/hooks/use-window-size/package.json:1`. This page covers `packages/hooks/use-window-size` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-window-size/src/index.ts`, `packages/hooks/use-window-size/tsup.config.ts`, `packages/hooks/use-window-size/vitest.setup.ts`, `packages/hooks/use-window-size/vitest.config.ts`, `packages/hooks/use-window-size/src/types.ts`, `packages/hooks/use-window-size/src/utils.ts`.

Selected declarations and module names in source order include `WindowSize`, `OnWindowSizeChange`, `UseWindowSizeOptions`, `UseWindowSizeReturn`, `isWindowAvailable`, `getWindowSize`, `areSizesEqual`, `useWindowSize`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-window-size"] --> N2["package.json"] --> N3["@usefy/use-window-size"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`, `@usefy/scroll-progress`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-window-size"]
```

## Read the implementation

Source `usefy/packages/hooks/use-window-size/src/index.ts:1`

```ts
export { useWindowSize } from "./useWindowSize";
export type {
  WindowSize,
  OnWindowSizeChange,
```

Source `usefy/packages/hooks/use-window-size/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-window-size/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-window-size/src/useWindowSize.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-window-size`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](02-usefy.md)
