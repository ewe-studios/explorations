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
