# @usefy/use-mount

A React hook that runs a callback once when the component mounts

Source `usefy/packages/hooks/use-mount/package.json:1`. This page covers `packages/hooks/use-mount` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-mount/src/index.ts`, `packages/hooks/use-mount/tsup.config.ts`, `packages/hooks/use-mount/vitest.setup.ts`, `packages/hooks/use-mount/vitest.config.ts`, `packages/hooks/use-mount/src/useMount.ts`.

Selected declarations and module names in source order include `useMount`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-mount"] --> N2["package.json"] --> N3["@usefy/use-mount"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-mount"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 10 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-mount/src/useMount.ts` · 1 matches

## Read the implementation

Source `usefy/packages/hooks/use-mount/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-mount/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

Source `usefy/packages/hooks/use-mount/vitest.config.ts:1`

```ts
import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
```

## Verification

Start with `packages/hooks/use-mount/src/useMount.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-mount`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](56-usefy-use-mutation-observer.md)
