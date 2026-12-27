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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/scroll-progress](13-usefy-scroll-progress.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-window-size/src/types.ts` · 13 matches
- `packages/hooks/use-window-size/src/utils.ts` · 3 matches
- `packages/hooks/use-window-size/src/useWindowSize.test.ts` · 2 matches
- `packages/hooks/use-window-size/src/useWindowSize.ts` · 1 matches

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

[usefy](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
