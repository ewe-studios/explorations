# @usefy/use-isomorphic-layout-effect

An SSR-safe useLayoutEffect that falls back to useEffect on the server

Source `usefy/packages/hooks/use-isomorphic-layout-effect/package.json:1`. This page covers `packages/hooks/use-isomorphic-layout-effect` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-isomorphic-layout-effect/src/index.ts`, `packages/hooks/use-isomorphic-layout-effect/tsup.config.ts`, `packages/hooks/use-isomorphic-layout-effect/vitest.setup.ts`, `packages/hooks/use-isomorphic-layout-effect/vitest.config.ts`, `packages/hooks/use-isomorphic-layout-effect/src/useIsomorphicLayoutEffect.ts`.

Selected declarations and module names in source order include `useIsomorphicLayoutEffect`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-isomorphic-layout-effect"] --> N2["package.json"] --> N3["@usefy/use-isomorphic-layout-effect"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/confetti`, `@usefy/hooks`, `@usefy/use-focus-trap`, `@usefy/use-scroll-lock`, `@usefy/use-scroll-position`, `@usefy/json-viewer`, `@usefy/qr-code`, `@usefy/qr-scanner`, `@usefy/scroll-progress`, `@usefy/signature-pad`, `@usefy/spotlight-tour`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-isomorphic-layout-effect"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/confetti](05-usefy-confetti.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/json-viewer](08-usefy-json-viewer.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/qr-code](11-usefy-qr-code.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/qr-scanner](12-usefy-qr-scanner.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/scroll-progress](13-usefy-scroll-progress.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/signature-pad](14-usefy-signature-pad.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/spotlight-tour](15-usefy-spotlight-tour.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-focus-trap](31-usefy-use-focus-trap.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-scroll-lock](71-usefy-use-scroll-lock.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-scroll-position](72-usefy-use-scroll-position.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 10 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-isomorphic-layout-effect/src/useIsomorphicLayoutEffect.ts` · 1 matches

## Read the implementation

Source `usefy/packages/hooks/use-isomorphic-layout-effect/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-isomorphic-layout-effect/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

Source `usefy/packages/hooks/use-isomorphic-layout-effect/vitest.config.ts:1`

```ts
import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
```

## Verification

Start with `packages/hooks/use-isomorphic-layout-effect/src/useIsomorphicLayoutEffect.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-isomorphic-layout-effect`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](45-usefy-use-key-press.md)
