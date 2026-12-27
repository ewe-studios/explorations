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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/spotlight-tour](15-usefy-spotlight-tour.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 13 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-mutation-observer/vitest.setup.ts` · 23 matches
- `packages/hooks/use-mutation-observer/src/types.ts` · 20 matches
- `packages/hooks/use-mutation-observer/src/utils.ts` · 5 matches
- `packages/hooks/use-mutation-observer/src/useMutationObserver.ts` · 1 matches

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
