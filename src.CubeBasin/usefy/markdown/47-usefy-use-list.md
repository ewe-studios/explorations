# @usefy/use-list

A React hook for managing array state with immutable updates

Source `usefy/packages/hooks/use-list/package.json:1`. This page covers `packages/hooks/use-list` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-list/src/index.ts`, `packages/hooks/use-list/tsup.config.ts`, `packages/hooks/use-list/vitest.setup.ts`, `packages/hooks/use-list/vitest.config.ts`, `packages/hooks/use-list/src/types.ts`, `packages/hooks/use-list/src/useList.ts`.

Selected declarations and module names in source order include `ListInitializer`, `UseListActions`, `UseListReturn`, `useList`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-list"] --> N2["package.json"] --> N3["@usefy/use-list"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-list"]
```

## Read the implementation

Source `usefy/packages/hooks/use-list/src/index.ts:1`

```ts
export { useList } from "./useList";
export type {
  ListInitializer,
  UseListActions,
```

Source `usefy/packages/hooks/use-list/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-list/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-list/src/useList.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-list`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](48-usefy-use-local-storage.md)
