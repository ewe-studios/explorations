# @usefy/use-throttle

A React hook for throttling values

Source `usefy/packages/hooks/use-throttle/package.json:1`. This page covers `packages/hooks/use-throttle` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-throttle/src/index.ts`, `packages/hooks/use-throttle/tsup.config.ts`, `packages/hooks/use-throttle/vitest.setup.ts`, `packages/hooks/use-throttle/vitest.config.ts`, `packages/hooks/use-throttle/src/useThrottle.ts`.

Selected declarations and module names in source order include `UseThrottleOptions`, `useThrottle`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-throttle"] --> N2["package.json"] --> N3["@usefy/use-throttle"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-debounce`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.

Declared dependencies include `@usefy/use-debounce`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-throttle"] --> N2["@usefy/use-debounce"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [usefy / @usefy/use-debounce](26-usefy-use-debounce.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 10 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-throttle/src/useThrottle.ts` · 4 matches

## Read the implementation

Source `usefy/packages/hooks/use-throttle/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-throttle/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

Source `usefy/packages/hooks/use-throttle/vitest.config.ts:1`

```ts
import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
```

## Verification

Start with `packages/hooks/use-throttle/src/useThrottle.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-throttle`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](81-usefy-use-timeout.md)
