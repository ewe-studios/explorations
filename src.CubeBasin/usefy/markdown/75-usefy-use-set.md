# @usefy/use-set

A React hook for managing Set state with immutable updates

Source `usefy/packages/hooks/use-set/package.json:1`. This page covers `packages/hooks/use-set` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-set/src/index.ts`, `packages/hooks/use-set/tsup.config.ts`, `packages/hooks/use-set/vitest.setup.ts`, `packages/hooks/use-set/vitest.config.ts`, `packages/hooks/use-set/src/types.ts`, `packages/hooks/use-set/src/useSet.ts`.

Selected declarations and module names in source order include `SetInitializer`, `UseSetActions`, `UseSetReturn`, `useSet`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-set"] --> N2["package.json"] --> N3["@usefy/use-set"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-set"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 11 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-set/src/types.ts` · 9 matches
- `packages/hooks/use-set/src/useSet.ts` · 2 matches

## Read the implementation

Source `usefy/packages/hooks/use-set/src/index.ts:1`

```ts
export { useSet } from "./useSet";
export type {
  SetInitializer,
  UseSetActions,
```

Source `usefy/packages/hooks/use-set/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-set/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-set/src/useSet.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-set`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](76-usefy-use-signal.md)
