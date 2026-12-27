# @usefy/use-async-fn

A React hook for running a manual-trigger async function with idle/pending/success/error lifecycle tracking and race-safe stale-response guarding

Source `usefy/packages/hooks/use-async-fn/package.json:1`. This page covers `packages/hooks/use-async-fn` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-async-fn/src/index.ts`, `packages/hooks/use-async-fn/tsup.config.ts`, `packages/hooks/use-async-fn/vitest.setup.ts`, `packages/hooks/use-async-fn/vitest.config.ts`, `packages/hooks/use-async-fn/src/types.ts`, `packages/hooks/use-async-fn/src/useAsyncFn.ts`.

Selected declarations and module names in source order include `AsyncStatus`, `AsyncFn`, `AsyncState`, `UseAsyncFnOptions`, `AsyncRunFn`, `UseAsyncFnReturn`, `useAsyncFn`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-async-fn"] --> N2["package.json"] --> N3["@usefy/use-async-fn"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-latest`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`, `@usefy/use-async`, `@usefy/use-polling`.

Declared dependencies include `@usefy/use-latest`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-async-fn"] --> N2["@usefy/use-latest"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [usefy / @usefy/use-latest](46-usefy-use-latest.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-async](18-usefy-use-async.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-polling](63-usefy-use-polling.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 11 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-async-fn/src/types.ts` · 13 matches
- `packages/hooks/use-async-fn/src/useAsyncFn.ts` · 1 matches
- `packages/hooks/use-async-fn/src/useAsyncFn.test.ts` · 1 matches

## Read the implementation

Source `usefy/packages/hooks/use-async-fn/src/index.ts:1`

```ts
export { useAsyncFn } from "./useAsyncFn";
export type {
  AsyncStatus,
  AsyncFn,
```

Source `usefy/packages/hooks/use-async-fn/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-async-fn/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-async-fn/src/useAsyncFn.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `test:coverage`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-async-fn`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](18-usefy-use-async.md)
