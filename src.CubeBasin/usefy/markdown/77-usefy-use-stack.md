# @usefy/use-stack

A React hook for managing LIFO stack state with immutable updates

Source `usefy/packages/hooks/use-stack/package.json:1`. This page covers `packages/hooks/use-stack` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-stack/src/index.ts`, `packages/hooks/use-stack/tsup.config.ts`, `packages/hooks/use-stack/vitest.setup.ts`, `packages/hooks/use-stack/vitest.config.ts`, `packages/hooks/use-stack/src/types.ts`, `packages/hooks/use-stack/src/useStack.ts`.

Selected declarations and module names in source order include `StackInitializer`, `UseStackActions`, `UseStackReturn`, `useStack`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-stack"] --> N2["package.json"] --> N3["@usefy/use-stack"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-stack"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 11 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-stack/src/types.ts` · 8 matches
- `packages/hooks/use-stack/src/useStack.ts` · 2 matches

## Read the implementation

Source `usefy/packages/hooks/use-stack/src/index.ts:1`

```ts
export { useStack } from "./useStack";
export type {
  StackInitializer,
  UseStackActions,
```

Source `usefy/packages/hooks/use-stack/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-stack/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-stack/src/useStack.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-stack`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](78-usefy-use-step.md)
