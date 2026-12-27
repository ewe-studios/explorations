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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/network-indicator](10-usefy-network-indicator.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-network-state/src/types.ts` · 19 matches
- `packages/hooks/use-network-state/src/useNetworkState.test.ts` · 12 matches
- `packages/hooks/use-network-state/src/utils.ts` · 6 matches
- `packages/hooks/use-network-state/src/useNetworkState.ts` · 1 matches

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
