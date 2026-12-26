# @usefy/use-local-storage

A React hook for persisting state in localStorage with automatic synchronization

Source `usefy/packages/hooks/use-local-storage/package.json:1`. This page covers `packages/hooks/use-local-storage` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-local-storage/src/index.ts`, `packages/hooks/use-local-storage/tsup.config.ts`, `packages/hooks/use-local-storage/vitest.setup.ts`, `packages/hooks/use-local-storage/vitest.config.ts`, `packages/hooks/use-local-storage/src/store.ts`, `packages/hooks/use-local-storage/src/useLocalStorage.ts`.

Selected declarations and module names in source order include `subscribe`, `notifyListeners`, `getListenerCount`, `clearAllListeners`, `InitialValue`, `UseLocalStorageOptions`, `UseLocalStorageReturn`, `useLocalStorage`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-local-storage"] --> N2["package.json"] --> N3["@usefy/use-local-storage"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-local-storage"]
```

## Read the implementation

Source `usefy/packages/hooks/use-local-storage/src/index.ts:1`

```ts
export {
  useLocalStorage,
  type UseLocalStorageOptions,
  type UseLocalStorageReturn,
```

Source `usefy/packages/hooks/use-local-storage/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-local-storage/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-local-storage/src/useLocalStorage.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-local-storage`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](49-usefy-use-long-press.md)
