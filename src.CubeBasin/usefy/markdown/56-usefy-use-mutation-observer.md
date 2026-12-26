# @usefy/use-mutation-observer

A React hook for observing DOM mutations using the MutationObserver API

Source `usefy/packages/hooks/use-mutation-observer/package.json:1`. This page covers `packages/hooks/use-mutation-observer` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-mutation-observer/src/index.ts`, `packages/hooks/use-mutation-observer/tsup.config.ts`, `packages/hooks/use-mutation-observer/vitest.setup.ts`, `packages/hooks/use-mutation-observer/vitest.config.ts`, `packages/hooks/use-mutation-observer/src/types.ts`, `packages/hooks/use-mutation-observer/src/utils.ts`.

Selected declarations and module names in source order include `MockMutationObserverInstance`, `mockObserverInstances`, `MockMutationObserver`, `createMockMutationRecord`, `simulateMutation`, `getLatestObserver`, `clearObserverInstances`, `isElementObserved`, `getObserveOptions`, `OnMutationCallback`, `UseMutationObserverOptions`, `UseMutationObserverReturn`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-mutation-observer"] --> N2["package.json"] --> N3["@usefy/use-mutation-observer"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`, `@usefy/spotlight-tour`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-mutation-observer"]
```

## Read the implementation

Source `usefy/packages/hooks/use-mutation-observer/src/index.ts:1`

```ts
export { useMutationObserver } from "./useMutationObserver";
export type {
  UseMutationObserverOptions,
  UseMutationObserverReturn,
```

Source `usefy/packages/hooks/use-mutation-observer/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-mutation-observer/vitest.setup.ts:1`

```ts
import { expect, afterEach, beforeEach, vi } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-mutation-observer/src/useMutationObserver.test.ts`, `packages/hooks/use-mutation-observer/src/utils.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `test:coverage`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-mutation-observer`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](57-usefy-use-network-state.md)
