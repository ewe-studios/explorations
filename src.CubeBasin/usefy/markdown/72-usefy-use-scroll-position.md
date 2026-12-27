# @usefy/use-scroll-position

A React hook for tracking the throttled scroll position (x, y) of the window or a given element

Source `usefy/packages/hooks/use-scroll-position/package.json:1`. This page covers `packages/hooks/use-scroll-position` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-scroll-position/src/index.ts`, `packages/hooks/use-scroll-position/tsup.config.ts`, `packages/hooks/use-scroll-position/vitest.setup.ts`, `packages/hooks/use-scroll-position/vitest.config.ts`, `packages/hooks/use-scroll-position/src/types.ts`, `packages/hooks/use-scroll-position/src/utils.ts`.

Selected declarations and module names in source order include `ScrollPosition`, `ScrollPositionTarget`, `UseScrollPositionOptions`, `UseScrollPositionReturn`, `ZERO_SCROLL_POSITION`, `isBrowser`, `isWindow`, `resolveScrollTarget`, `getScrollPosition`, `arePositionsEqual`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-scroll-position"] --> N2["package.json"] --> N3["@usefy/use-scroll-position"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-isomorphic-layout-effect`, `@usefy/use-latest`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`, `@usefy/scroll-progress`.

Declared dependencies include `@usefy/use-isomorphic-layout-effect`, `@usefy/use-latest`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-scroll-position"] --> N2["@usefy/use-isomorphic-layout-effect"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [usefy / @usefy/use-isomorphic-layout-effect](44-usefy-use-isomorphic-layout-effect.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-latest](46-usefy-use-latest.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/scroll-progress](13-usefy-scroll-progress.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-scroll-position/src/types.ts` · 8 matches
- `packages/hooks/use-scroll-position/src/utils.ts` · 7 matches
- `packages/hooks/use-scroll-position/src/useScrollPosition.test.ts` · 3 matches
- `packages/hooks/use-scroll-position/src/useScrollPosition.ts` · 2 matches

## Read the implementation

Source `usefy/packages/hooks/use-scroll-position/src/index.ts:1`

```ts
export { useScrollPosition } from "./useScrollPosition";
export type {
  ScrollPosition,
  ScrollPositionTarget,
```

Source `usefy/packages/hooks/use-scroll-position/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-scroll-position/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-scroll-position/src/useScrollPosition.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `test:coverage`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-scroll-position`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](73-usefy-use-selection.md)
