# @usefy/use-idle

A React hook that reports user inactivity after a timeout, with throttled activity listeners, visibility awareness, and SSR support

Source `usefy/packages/hooks/use-idle/package.json:1`. This page covers `packages/hooks/use-idle` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-idle/src/index.ts`, `packages/hooks/use-idle/tsup.config.ts`, `packages/hooks/use-idle/vitest.setup.ts`, `packages/hooks/use-idle/vitest.config.ts`, `packages/hooks/use-idle/src/types.ts`, `packages/hooks/use-idle/src/utils.ts`.

Selected declarations and module names in source order include `IdleEventTarget`, `UseIdleOptions`, `UseIdleReturn`, `DEFAULT_IDLE_EVENTS`, `ACTIVITY_THROTTLE_MS`, `VISIBILITY_CHANGE_EVENT`, `isBrowser`, `isDocumentAvailable`, `resolveIdleTarget`, `useIdle`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-idle"] --> N2["package.json"] --> N3["@usefy/use-idle"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-idle"]
```

## Read the implementation

Source `usefy/packages/hooks/use-idle/src/index.ts:1`

```ts
export { useIdle } from "./useIdle";
export type {
  IdleEventTarget,
  UseIdleOptions,
```

Source `usefy/packages/hooks/use-idle/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-idle/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-idle/src/useIdle.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-idle`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](38-usefy-use-infinite-scroll.md)
