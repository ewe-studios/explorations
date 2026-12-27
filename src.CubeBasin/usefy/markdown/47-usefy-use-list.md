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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 11 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-list/src/types.ts` · 12 matches
- `packages/hooks/use-list/src/useList.ts` · 2 matches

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
