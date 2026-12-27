# @usefy/use-history-state

A React hook for undo/redo state history with time-travel

Source `usefy/packages/hooks/use-history-state/package.json:1`. This page covers `packages/hooks/use-history-state` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-history-state/src/index.ts`, `packages/hooks/use-history-state/tsup.config.ts`, `packages/hooks/use-history-state/vitest.setup.ts`, `packages/hooks/use-history-state/vitest.config.ts`, `packages/hooks/use-history-state/src/types.ts`, `packages/hooks/use-history-state/src/useHistoryState.ts`.

Selected declarations and module names in source order include `HistoryStateInitializer`, `HistoryStateUpdater`, `UseHistoryStateOptions`, `UseHistoryStateReturn`, `useHistoryState`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-history-state"] --> N2["package.json"] --> N3["@usefy/use-history-state"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-history-state"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-history-state/src/types.ts` · 16 matches
- `packages/hooks/use-history-state/src/useHistoryState.ts` · 6 matches

## Read the implementation

Source `usefy/packages/hooks/use-history-state/src/index.ts:1`

```ts
export { useHistoryState } from "./useHistoryState";
export type {
  HistoryStateInitializer,
  HistoryStateUpdater,
```

Source `usefy/packages/hooks/use-history-state/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-history-state/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-history-state/src/useHistoryState.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-history-state`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](35-usefy-use-hotkeys.md)
