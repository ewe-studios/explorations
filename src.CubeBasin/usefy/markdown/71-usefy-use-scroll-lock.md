# @usefy/use-scroll-lock

A React hook to lock body scroll for modals, drawers, and menus — with iOS handling, a nested lock counter, and scroll-position restore

Source `usefy/packages/hooks/use-scroll-lock/package.json:1`. This page covers `packages/hooks/use-scroll-lock` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-scroll-lock/src/index.ts`, `packages/hooks/use-scroll-lock/tsup.config.ts`, `packages/hooks/use-scroll-lock/vitest.setup.ts`, `packages/hooks/use-scroll-lock/vitest.config.ts`, `packages/hooks/use-scroll-lock/src/types.ts`, `packages/hooks/use-scroll-lock/src/utils.ts`.

Selected declarations and module names in source order include `UseScrollLockOptions`, `UseScrollLockReturn`, `isBrowser`, `isIOS`, `getScrollbarWidth`, `useScrollLock`, `lockBodyScroll`, `unlockBodyScroll`, `getScrollLockCount`, `resetScrollLockState`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-scroll-lock"] --> N2["package.json"] --> N3["@usefy/use-scroll-lock"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-isomorphic-layout-effect`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`, `@usefy/spotlight-tour`.

Declared dependencies include `@usefy/use-isomorphic-layout-effect`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-scroll-lock"] --> N2["@usefy/use-isomorphic-layout-effect"]
```

## Read the implementation

Source `usefy/packages/hooks/use-scroll-lock/src/index.ts:1`

```ts
export { useScrollLock } from "./useScrollLock";
export type { UseScrollLockOptions, UseScrollLockReturn } from "./types";
// Public helpers: the platform/environment checks callers may want when
// replicating the body-lock behavior. The module-level lock manager
```

Source `usefy/packages/hooks/use-scroll-lock/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-scroll-lock/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-scroll-lock/src/scrollLockManager.test.ts`, `packages/hooks/use-scroll-lock/src/useScrollLock.test.ts`, `packages/hooks/use-scroll-lock/src/utils.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `test:coverage`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-scroll-lock`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](72-usefy-use-scroll-position.md)
