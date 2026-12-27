# @usefy/use-unmount

A React hook that executes a callback when the component unmounts

Source `usefy/packages/hooks/use-unmount/package.json:1`. This page covers `packages/hooks/use-unmount` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-unmount/src/index.ts`, `packages/hooks/use-unmount/tsup.config.ts`, `packages/hooks/use-unmount/vitest.setup.ts`, `packages/hooks/use-unmount/vitest.config.ts`, `packages/hooks/use-unmount/src/useUnmount.ts`.

Selected declarations and module names in source order include `UseUnmountOptions`, `useUnmount`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-unmount"] --> N2["package.json"] --> N3["@usefy/use-unmount"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`, `@usefy/use-raf-state`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-unmount"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-raf-state](67-usefy-use-raf-state.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 10 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-unmount/src/useUnmount.ts` · 3 matches

## Read the implementation

Source `usefy/packages/hooks/use-unmount/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-unmount/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

Source `usefy/packages/hooks/use-unmount/vitest.config.ts:1`

```ts
import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
```

## Verification

Start with `packages/hooks/use-unmount/src/useUnmount.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-unmount`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](85-usefy-use-update-effect.md)
