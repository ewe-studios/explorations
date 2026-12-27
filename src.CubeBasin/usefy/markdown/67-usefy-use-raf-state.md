# @usefy/use-raf-state

A useState replacement that batches state updates to requestAnimationFrame, coalescing rapid updates (scroll / resize / pointer / animation) to at most one render per frame

Source `usefy/packages/hooks/use-raf-state/package.json:1`. This page covers `packages/hooks/use-raf-state` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-raf-state/src/index.ts`, `packages/hooks/use-raf-state/tsup.config.ts`, `packages/hooks/use-raf-state/vitest.setup.ts`, `packages/hooks/use-raf-state/vitest.config.ts`, `packages/hooks/use-raf-state/src/useRafState.ts`.

Selected declarations and module names in source order include `UseRafStateReturn`, `useRafState`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-raf-state"] --> N2["package.json"] --> N3["@usefy/use-raf-state"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-unmount`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`, `@usefy/json-viewer`.

Declared dependencies include `@usefy/use-unmount`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-raf-state"] --> N2["@usefy/use-unmount"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [usefy / @usefy/use-unmount](84-usefy-use-unmount.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/json-viewer](08-usefy-json-viewer.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 10 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-raf-state/src/useRafState.test.ts` · 6 matches
- `packages/hooks/use-raf-state/src/useRafState.ts` · 3 matches

## Read the implementation

Source `usefy/packages/hooks/use-raf-state/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-raf-state/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

Source `usefy/packages/hooks/use-raf-state/vitest.config.ts:1`

```ts
import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
```

## Verification

Start with `packages/hooks/use-raf-state/src/useRafState.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `test:coverage`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-raf-state`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](68-usefy-use-reduced-motion.md)
