# @usefy/use-intersection-observer

A React hook for observing element visibility using Intersection Observer API

Source `usefy/packages/hooks/use-intersection-observer/package.json:1`. This page covers `packages/hooks/use-intersection-observer` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-intersection-observer/src/index.ts`, `packages/hooks/use-intersection-observer/tsup.config.ts`, `packages/hooks/use-intersection-observer/vitest.setup.ts`, `packages/hooks/use-intersection-observer/vitest.config.ts`, `packages/hooks/use-intersection-observer/src/types.ts`, `packages/hooks/use-intersection-observer/src/utils.ts`.

Selected declarations and module names in source order include `MockIntersectionObserverCallback`, `MockIntersectionObserverInstance`, `mockObserverInstances`, `MockIntersectionObserver`, `createMockEntry`, `simulateIntersection`, `simulateMultipleIntersections`, `getLatestObserver`, `clearObserverInstances`, `MockIntersectionObserverEntry`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-intersection-observer"] --> N2["package.json"] --> N3["@usefy/use-intersection-observer"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/web`, `@usefy/hooks`, `@usefy/use-infinite-scroll`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-intersection-observer"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-infinite-scroll](38-usefy-use-infinite-scroll.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/web](04-usefy-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 13 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-intersection-observer/vitest.setup.ts` · 38 matches
- `packages/hooks/use-intersection-observer/src/types.ts` · 23 matches
- `packages/hooks/use-intersection-observer/src/utils.ts` · 5 matches
- `packages/hooks/use-intersection-observer/src/useIntersectionObserver.ts` · 2 matches

## Read the implementation

Source `usefy/packages/hooks/use-intersection-observer/src/index.ts:1`

```ts
export { useIntersectionObserver } from "./useIntersectionObserver";
export type {
  UseIntersectionObserverOptions,
  UseIntersectionObserverReturn,
```

Source `usefy/packages/hooks/use-intersection-observer/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-intersection-observer/vitest.setup.ts:1`

```ts
import { expect, afterEach, beforeEach, vi } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-intersection-observer/src/useIntersectionObserver.test.ts`, `packages/hooks/use-intersection-observer/src/utils.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-intersection-observer`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](41-usefy-use-interval.md)
