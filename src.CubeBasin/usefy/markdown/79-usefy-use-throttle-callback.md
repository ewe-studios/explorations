# @usefy/use-throttle-callback

A React hook for throttling callback functions

Source `usefy/packages/hooks/use-throttle-callback/package.json:1`. This page covers `packages/hooks/use-throttle-callback` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-throttle-callback/src/index.ts`, `packages/hooks/use-throttle-callback/tsup.config.ts`, `packages/hooks/use-throttle-callback/vitest.setup.ts`, `packages/hooks/use-throttle-callback/vitest.config.ts`, `packages/hooks/use-throttle-callback/src/useThrottleCallback.ts`.

Selected declarations and module names in source order include `UseThrottleCallbackOptions`, `ThrottledFunction`, `useThrottleCallback`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-throttle-callback"] --> N2["package.json"] --> N3["@usefy/use-throttle-callback"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-debounce-callback`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.

Declared dependencies include `@usefy/use-debounce-callback`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-throttle-callback"] --> N2["@usefy/use-debounce-callback"]
```

## Read the implementation

Source `usefy/packages/hooks/use-throttle-callback/src/index.ts:1`

```ts
export {
  useThrottleCallback,
  type UseThrottleCallbackOptions,
  type ThrottledFunction,
```

Source `usefy/packages/hooks/use-throttle-callback/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-throttle-callback/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-throttle-callback/src/useThrottleCallback.test.tsx`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-throttle-callback`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](80-usefy-use-throttle.md)
