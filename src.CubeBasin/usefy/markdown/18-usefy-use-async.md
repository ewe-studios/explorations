# @usefy/use-async

A React hook for the full lifecycle of a single async task — object-style state, immediate auto-run, and AbortController cancellation

Source `usefy/packages/hooks/use-async/package.json:1`. This page covers `packages/hooks/use-async` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-async/src/index.ts`, `packages/hooks/use-async/tsup.config.ts`, `packages/hooks/use-async/vitest.setup.ts`, `packages/hooks/use-async/vitest.config.ts`, `packages/hooks/use-async/src/types.ts`, `packages/hooks/use-async/src/useAsync.ts`.

Selected declarations and module names in source order include `AsyncFnWithSignal`, `AsyncExecuteFn`, `UseAsyncOptions`, `UseAsyncReturn`, `useAsync`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-async"] --> N2["package.json"] --> N3["@usefy/use-async"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-async-fn`, `@usefy/use-latest`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`, `@usefy/use-polling`.

Declared dependencies include `@usefy/use-async-fn`, `@usefy/use-latest`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-async"] --> N2["@usefy/use-async-fn"]
```

## Read the implementation

Source `usefy/packages/hooks/use-async/src/index.ts:1`

```ts
export { useAsync } from "./useAsync";
export type {
  AsyncFnWithSignal,
  AsyncExecuteFn,
```

Source `usefy/packages/hooks/use-async/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-async/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-async/src/useAsync.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `test:coverage`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-async`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](19-usefy-use-click-any-where.md)
