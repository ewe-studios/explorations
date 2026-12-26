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
