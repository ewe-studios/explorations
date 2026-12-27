# @usefy/use-counter

A React hook for counter state management

Source `usefy/packages/hooks/use-counter/package.json:1`. This page covers `packages/hooks/use-counter` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-counter/src/index.ts`, `packages/hooks/use-counter/tsup.config.ts`, `packages/hooks/use-counter/vitest.setup.ts`, `packages/hooks/use-counter/vitest.config.ts`, `packages/hooks/use-counter/src/useCounter.ts`.

Selected declarations and module names in source order include `UseCounterReturn`, `useCounter`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-counter"] --> N2["package.json"] --> N3["@usefy/use-counter"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-counter"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 10 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-counter/src/useCounter.ts` · 6 matches

## Read the implementation

Source `usefy/packages/hooks/use-counter/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-counter/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

Source `usefy/packages/hooks/use-counter/vitest.config.ts:1`

```ts
import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
```

## Verification

Start with `packages/hooks/use-counter/src/useCounter.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-counter`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](24-usefy-use-dark-mode.md)
