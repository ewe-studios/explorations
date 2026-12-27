# @usefy/network-indicator

Drop-in React online/offline status banner — offline warning plus an auto-dismissing "back online" confirmation, zero-config and SSR-safe

Source `usefy/packages/network-indicator/package.json:1`. This page covers `packages/network-indicator` at `aad13425f300`.

## Where the code lives

`packages/network-indicator/src/index.ts`, `packages/network-indicator/tsup.config.ts`, `packages/network-indicator/vitest.setup.ts`, `packages/network-indicator/vitest.config.ts`, `packages/network-indicator/src/NetworkIndicator.tsx`.

Selected declarations and module names in source order include `NetworkIndicatorPosition`, `NetworkIndicatorState`, `NetworkIndicatorProps`, `DEFAULT_OFFLINE_MESSAGE`, `DEFAULT_ONLINE_MESSAGE`, `DEFAULT_ONLINE_DURATION`, `NetworkIndicator`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/network-indicator"] --> N2["package.json"] --> N3["@usefy/network-indicator"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-event-callback`, `@usefy/use-network-state`, `@usefy/use-timeout`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/web`.

Declared dependencies include `@usefy/use-event-callback`, `@usefy/use-network-state`, `@usefy/use-timeout`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/network-indicator"] --> N2["@usefy/use-event-callback"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [usefy / @usefy/use-event-callback](29-usefy-use-event-callback.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-network-state](57-usefy-use-network-state.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-timeout](81-usefy-use-timeout.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/web](04-usefy-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 11 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `packages/network-indicator/src/NetworkIndicator.tsx` · 20 matches
- `packages/network-indicator/src/NetworkIndicator.test.tsx` · 4 matches

## Read the implementation

Source `usefy/packages/network-indicator/src/index.ts:1`

```ts
export {
  NetworkIndicator,
  DEFAULT_OFFLINE_MESSAGE,
  DEFAULT_ONLINE_MESSAGE,
```

Source `usefy/packages/network-indicator/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/network-indicator/vitest.setup.ts:1`

```ts
import { expect, afterEach, vi } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/network-indicator/src/NetworkIndicator.test.tsx`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/network-indicator`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](11-usefy-qr-code.md)
