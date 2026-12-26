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
