# @usefy/use-session-storage

A React hook for persisting state in sessionStorage

Source `usefy/packages/hooks/use-session-storage/package.json:1`. This page covers `packages/hooks/use-session-storage` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-session-storage/src/index.ts`, `packages/hooks/use-session-storage/tsup.config.ts`, `packages/hooks/use-session-storage/vitest.setup.ts`, `packages/hooks/use-session-storage/vitest.config.ts`, `packages/hooks/use-session-storage/src/store.ts`, `packages/hooks/use-session-storage/src/useSessionStorage.ts`.

Selected declarations and module names in source order include `subscribe`, `notifyListeners`, `getListenerCount`, `clearAllListeners`, `InitialValue`, `UseSessionStorageOptions`, `UseSessionStorageReturn`, `useSessionStorage`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-session-storage"] --> N2["package.json"] --> N3["@usefy/use-session-storage"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-session-storage"]
```

## Read the implementation

Source `usefy/packages/hooks/use-session-storage/src/index.ts:1`

```ts
export {
  useSessionStorage,
  type UseSessionStorageOptions,
  type UseSessionStorageReturn,
```

Source `usefy/packages/hooks/use-session-storage/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-session-storage/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-session-storage/src/useSessionStorage.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-session-storage`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](75-usefy-use-set.md)
