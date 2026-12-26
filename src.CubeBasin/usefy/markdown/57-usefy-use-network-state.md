# @usefy/use-network-state

A React hook for tracking online/offline status and the Network Information API (effectiveType, downlink, saveData) with SSR support

Source `usefy/packages/hooks/use-network-state/package.json:1`. This page covers `packages/hooks/use-network-state` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-network-state/src/index.ts`, `packages/hooks/use-network-state/tsup.config.ts`, `packages/hooks/use-network-state/vitest.setup.ts`, `packages/hooks/use-network-state/vitest.config.ts`, `packages/hooks/use-network-state/src/types.ts`, `packages/hooks/use-network-state/src/utils.ts`.

Selected declarations and module names in source order include `EffectiveConnectionType`, `ConnectionType`, `NetworkState`, `UseNetworkStateReturn`, `NetworkInformationLike`, `SERVER_NETWORK_STATE`, `isNavigatorAvailable`, `getConnection`, `isNetworkInformationSupported`, `getNetworkState`, `areNetworkStatesEqual`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-network-state"] --> N2["package.json"] --> N3["@usefy/use-network-state"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`, `@usefy/network-indicator`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-network-state"]
```

## Read the implementation

Source `usefy/packages/hooks/use-network-state/src/index.ts:1`

```ts
export { useNetworkState } from "./useNetworkState";
export type {
  NetworkState,
  UseNetworkStateReturn,
```

Source `usefy/packages/hooks/use-network-state/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-network-state/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-network-state/src/useNetworkState.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-network-state`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](58-usefy-use-object-state.md)
