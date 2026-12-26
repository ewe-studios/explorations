# @usefy/use-interval

A React hook for declarative setInterval with automatic cleanup and start/stop controls

Source `usefy/packages/hooks/use-interval/package.json:1`. This page covers `packages/hooks/use-interval` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-interval/src/index.ts`, `packages/hooks/use-interval/tsup.config.ts`, `packages/hooks/use-interval/vitest.setup.ts`, `packages/hooks/use-interval/vitest.config.ts`, `packages/hooks/use-interval/src/useInterval.ts`.

Selected declarations and module names in source order include `IntervalDelay`, `UseIntervalCallback`, `UseIntervalOptions`, `UseIntervalReturn`, `useInterval`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-interval"] --> N2["package.json"] --> N3["@usefy/use-interval"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/web`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-interval"]
```

## Read the implementation

Source `usefy/packages/hooks/use-interval/src/index.ts:1`

```ts
export {
  useInterval,
  type IntervalDelay,
  type UseIntervalCallback,
```

Source `usefy/packages/hooks/use-interval/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-interval/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-interval/src/useInterval.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-interval`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](42-usefy-use-is-client.md)
