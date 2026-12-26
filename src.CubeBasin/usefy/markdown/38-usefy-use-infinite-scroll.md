# @usefy/use-infinite-scroll

A React hook for sentinel-driven infinite scrolling built on IntersectionObserver

Source `usefy/packages/hooks/use-infinite-scroll/package.json:1`. This page covers `packages/hooks/use-infinite-scroll` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-infinite-scroll/src/index.ts`, `packages/hooks/use-infinite-scroll/tsup.config.ts`, `packages/hooks/use-infinite-scroll/vitest.setup.ts`, `packages/hooks/use-infinite-scroll/vitest.config.ts`, `packages/hooks/use-infinite-scroll/src/types.ts`, `packages/hooks/use-infinite-scroll/src/useInfiniteScroll.ts`.

Selected declarations and module names in source order include `MockIntersectionObserverInstance`, `mockObserverInstances`, `MockIntersectionObserver`, `createMockEntry`, `simulateIntersection`, `getLatestObserver`, `clearObserverInstances`, `LoadMoreFn`, `UseInfiniteScrollOptions`, `UseInfiniteScrollRef`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-infinite-scroll"] --> N2["package.json"] --> N3["@usefy/use-infinite-scroll"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-intersection-observer`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.

Declared dependencies include `@usefy/use-intersection-observer`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-infinite-scroll"] --> N2["@usefy/use-intersection-observer"]
```

## Read the implementation

Source `usefy/packages/hooks/use-infinite-scroll/src/index.ts:1`

```ts
export { useInfiniteScroll } from "./useInfiniteScroll";
export type {
  LoadMoreFn,
  UseInfiniteScrollOptions,
```

Source `usefy/packages/hooks/use-infinite-scroll/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-infinite-scroll/vitest.setup.ts:1`

```ts
import { expect, afterEach, beforeEach, vi } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-infinite-scroll/src/useInfiniteScroll.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-infinite-scroll`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](39-usefy-use-init.md)
