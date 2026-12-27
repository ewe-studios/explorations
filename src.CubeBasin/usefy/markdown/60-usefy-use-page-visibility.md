# @usefy/use-page-visibility

A React hook for tracking document/tab visibility (foreground vs. background) via the Page Visibility API, with an optional onChange callback and SSR support

Source `usefy/packages/hooks/use-page-visibility/package.json:1`. This page covers `packages/hooks/use-page-visibility` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-page-visibility/src/index.ts`, `packages/hooks/use-page-visibility/tsup.config.ts`, `packages/hooks/use-page-visibility/vitest.setup.ts`, `packages/hooks/use-page-visibility/vitest.config.ts`, `packages/hooks/use-page-visibility/src/types.ts`, `packages/hooks/use-page-visibility/src/utils.ts`.

Selected declarations and module names in source order include `PageVisibilityState`, `OnVisibilityChange`, `UsePageVisibilityReturn`, `SERVER_PAGE_VISIBILITY`, `isDocumentAvailable`, `isPageVisibilitySupported`, `getVisibilityState`, `getPageVisibility`, `usePageVisibility`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-page-visibility"] --> N2["package.json"] --> N3["@usefy/use-page-visibility"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/confetti`, `@usefy/hooks`, `@usefy/qr-scanner`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-page-visibility"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/confetti](05-usefy-confetti.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/qr-scanner](12-usefy-qr-scanner.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-page-visibility/src/utils.ts` · 5 matches
- `packages/hooks/use-page-visibility/src/types.ts` · 3 matches
- `packages/hooks/use-page-visibility/src/usePageVisibility.test.ts` · 2 matches
- `packages/hooks/use-page-visibility/src/usePageVisibility.ts` · 1 matches

## Read the implementation

Source `usefy/packages/hooks/use-page-visibility/src/index.ts:1`

```ts
export { usePageVisibility } from "./usePageVisibility";
export type {
  PageVisibilityState,
  OnVisibilityChange,
```

Source `usefy/packages/hooks/use-page-visibility/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-page-visibility/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-page-visibility/src/usePageVisibility.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-page-visibility`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](61-usefy-use-pagination.md)
