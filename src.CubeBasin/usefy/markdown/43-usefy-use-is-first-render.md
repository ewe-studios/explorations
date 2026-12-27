# @usefy/use-is-first-render

A React hook that returns true only on the first render

Source `usefy/packages/hooks/use-is-first-render/package.json:1`. This page covers `packages/hooks/use-is-first-render` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-is-first-render/src/index.ts`, `packages/hooks/use-is-first-render/tsup.config.ts`, `packages/hooks/use-is-first-render/vitest.setup.ts`, `packages/hooks/use-is-first-render/vitest.config.ts`, `packages/hooks/use-is-first-render/src/useIsFirstRender.ts`.

Selected declarations and module names in source order include `useIsFirstRender`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-is-first-render"] --> N2["package.json"] --> N3["@usefy/use-is-first-render"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-is-first-render"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 10 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-is-first-render/src/useIsFirstRender.ts` · 1 matches

## Read the implementation

Source `usefy/packages/hooks/use-is-first-render/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-is-first-render/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

Source `usefy/packages/hooks/use-is-first-render/vitest.config.ts:1`

```ts
import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
```

## Verification

Start with `packages/hooks/use-is-first-render/src/useIsFirstRender.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-is-first-render`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](44-usefy-use-isomorphic-layout-effect.md)
