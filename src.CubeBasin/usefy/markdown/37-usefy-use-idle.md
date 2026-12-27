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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-idle/src/utils.ts` · 6 matches
- `packages/hooks/use-idle/src/types.ts` · 6 matches
- `packages/hooks/use-idle/src/useIdle.test.ts` · 3 matches
- `packages/hooks/use-idle/src/useIdle.ts` · 1 matches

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
