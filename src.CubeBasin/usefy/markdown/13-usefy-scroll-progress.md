# @usefy/scroll-progress

Drop-in React reading-progress bar — a thin fixed bar that fills as you scroll the page or any scrollable container, zero-config, accessible, and SSR-safe

Source `usefy/packages/scroll-progress/package.json:1`. This page covers `packages/scroll-progress` at `aad13425f300`.

## Where the code lives

`packages/scroll-progress/src/index.ts`, `packages/scroll-progress/tsup.config.ts`, `packages/scroll-progress/vitest.setup.ts`, `packages/scroll-progress/vitest.config.ts`, `packages/scroll-progress/src/ScrollProgress.tsx`.

Selected declarations and module names in source order include `ScrollProgressPosition`, `ScrollProgressProps`, `DEFAULT_BAR_COLOR`, `DEFAULT_BAR_HEIGHT`, `DEFAULT_Z_INDEX`, `DEFAULT_ARIA_LABEL`, `ScrollProgress`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/scroll-progress"] --> N2["package.json"] --> N3["@usefy/scroll-progress"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-isomorphic-layout-effect`, `@usefy/use-scroll-position`, `@usefy/use-window-size`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/web`.

Declared dependencies include `@usefy/use-isomorphic-layout-effect`, `@usefy/use-scroll-position`, `@usefy/use-window-size`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/scroll-progress"] --> N2["@usefy/use-isomorphic-layout-effect"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [usefy / @usefy/use-isomorphic-layout-effect](44-usefy-use-isomorphic-layout-effect.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-scroll-position](72-usefy-use-scroll-position.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-window-size](87-usefy-use-window-size.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/web](04-usefy-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 11 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `packages/scroll-progress/src/ScrollProgress.tsx` · 19 matches
- `packages/scroll-progress/src/ScrollProgress.test.tsx` · 6 matches

## Read the implementation

Source `usefy/packages/scroll-progress/src/index.ts:1`

```ts
export {
  ScrollProgress,
  DEFAULT_BAR_COLOR,
  DEFAULT_BAR_HEIGHT,
```

Source `usefy/packages/scroll-progress/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/scroll-progress/vitest.setup.ts:1`

```ts
import { expect, afterEach, vi } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/scroll-progress/src/ScrollProgress.test.tsx`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/scroll-progress`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](14-usefy-signature-pad.md)
