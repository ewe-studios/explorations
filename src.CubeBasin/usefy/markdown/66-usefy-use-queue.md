# @usefy/use-queue

A React hook for managing FIFO queue state with immutable updates

Source `usefy/packages/hooks/use-queue/package.json:1`. This page covers `packages/hooks/use-queue` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-queue/src/index.ts`, `packages/hooks/use-queue/tsup.config.ts`, `packages/hooks/use-queue/vitest.setup.ts`, `packages/hooks/use-queue/vitest.config.ts`, `packages/hooks/use-queue/src/types.ts`, `packages/hooks/use-queue/src/useQueue.ts`.

Selected declarations and module names in source order include `QueueInitializer`, `UseQueueActions`, `UseQueueReturn`, `useQueue`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-queue"] --> N2["package.json"] --> N3["@usefy/use-queue"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-queue"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 11 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-queue/src/types.ts` · 8 matches
- `packages/hooks/use-queue/src/useQueue.ts` · 2 matches

## Read the implementation

Source `usefy/packages/hooks/use-queue/src/index.ts:1`

```ts
export { useQueue } from "./useQueue";
export type {
  QueueInitializer,
  UseQueueActions,
```

Source `usefy/packages/hooks/use-queue/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-queue/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-queue/src/useQueue.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-queue`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](67-usefy-use-raf-state.md)
