# @usefy/use-map

A React hook for managing Map state with immutable updates

Source `usefy/packages/hooks/use-map/package.json:1`. This page covers `packages/hooks/use-map` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-map/src/index.ts`, `packages/hooks/use-map/tsup.config.ts`, `packages/hooks/use-map/vitest.setup.ts`, `packages/hooks/use-map/vitest.config.ts`, `packages/hooks/use-map/src/types.ts`, `packages/hooks/use-map/src/useMap.ts`.

Selected declarations and module names in source order include `MapInitializer`, `UseMapActions`, `UseMapReturn`, `useMap`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-map"] --> N2["package.json"] --> N3["@usefy/use-map"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-map"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 11 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-map/src/types.ts` · 9 matches
- `packages/hooks/use-map/src/useMap.ts` · 3 matches

## Read the implementation

Source `usefy/packages/hooks/use-map/src/index.ts:1`

```ts
export { useMap } from "./useMap";
export type {
  MapInitializer,
  UseMapActions,
```

Source `usefy/packages/hooks/use-map/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-map/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-map/src/useMap.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-map`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](51-usefy-use-measure.md)
