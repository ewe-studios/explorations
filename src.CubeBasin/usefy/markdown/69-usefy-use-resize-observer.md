# @usefy/use-resize-observer

A React hook for observing element size changes using ResizeObserver API

Source `usefy/packages/hooks/use-resize-observer/package.json:1`. This page covers `packages/hooks/use-resize-observer` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-resize-observer/src/index.ts`, `packages/hooks/use-resize-observer/tsup.config.ts`, `packages/hooks/use-resize-observer/vitest.setup.ts`, `packages/hooks/use-resize-observer/vitest.config.ts`, `packages/hooks/use-resize-observer/src/types.ts`, `packages/hooks/use-resize-observer/src/utils.ts`.

Selected declarations and module names in source order include `MockResizeObserverInstance`, `mockObserverInstances`, `MockResizeObserver`, `createMockResizeEntry`, `simulateResize`, `simulateMultipleResizes`, `getLatestObserver`, `getObserverAt`, `getAllObservers`, `clearObserverInstances`, `isElementObserved`, `getObserveOptions`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-resize-observer"] --> N2["package.json"] --> N3["@usefy/use-resize-observer"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`, `@usefy/use-measure`, `@usefy/json-viewer`, `@usefy/spotlight-tour`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-resize-observer"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/json-viewer](08-usefy-json-viewer.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/spotlight-tour](15-usefy-spotlight-tour.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-measure](51-usefy-use-measure.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 15 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-resize-observer/src/types.ts` · 35 matches
- `packages/hooks/use-resize-observer/vitest.setup.ts` · 24 matches
- `packages/hooks/use-resize-observer/src/utils.ts` · 8 matches
- `packages/hooks/use-resize-observer/src/useResizeObserver.ts` · 2 matches

## Read the implementation

Source `usefy/packages/hooks/use-resize-observer/src/index.ts:1`

```ts
export { useResizeObserver } from "./useResizeObserver";
export type {
  UseResizeObserverOptions,
  UseResizeObserverReturn,
```

Source `usefy/packages/hooks/use-resize-observer/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-resize-observer/vitest.setup.ts:1`

```ts
import { expect, afterEach, beforeEach, vi } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-resize-observer/src/useResizeObserver.test.ts`, `packages/hooks/use-resize-observer/src/utils.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `test:coverage`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-resize-observer`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](70-usefy-use-script.md)
