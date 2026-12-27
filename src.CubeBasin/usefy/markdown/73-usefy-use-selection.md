# @usefy/use-selection

A React hook for managing multi/single selection state for lists and tables, backed by a Set

Source `usefy/packages/hooks/use-selection/package.json:1`. This page covers `packages/hooks/use-selection` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-selection/src/index.ts`, `packages/hooks/use-selection/tsup.config.ts`, `packages/hooks/use-selection/vitest.setup.ts`, `packages/hooks/use-selection/vitest.config.ts`, `packages/hooks/use-selection/src/types.ts`, `packages/hooks/use-selection/src/useSelection.ts`.

Selected declarations and module names in source order include `SelectionKey`, `UseSelectionOptions`, `UseSelectionReturn`, `useSelection`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-selection"] --> N2["package.json"] --> N3["@usefy/use-selection"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-selection"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 11 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-selection/src/types.ts` · 16 matches
- `packages/hooks/use-selection/src/useSelection.test.ts` · 4 matches
- `packages/hooks/use-selection/src/useSelection.ts` · 1 matches

## Read the implementation

Source `usefy/packages/hooks/use-selection/src/index.ts:1`

```ts
export { useSelection } from "./useSelection";
export type {
  SelectionKey,
  UseSelectionOptions,
```

Source `usefy/packages/hooks/use-selection/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-selection/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-selection/src/useSelection.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-selection`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](74-usefy-use-session-storage.md)
