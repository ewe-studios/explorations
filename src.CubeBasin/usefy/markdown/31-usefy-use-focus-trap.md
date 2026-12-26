# @usefy/use-focus-trap

A React hook that traps keyboard focus inside a subtree (modals/dialogs) — Tab/Shift+Tab cycling, initial focus, and focus restore on close

Source `usefy/packages/hooks/use-focus-trap/package.json:1`. This page covers `packages/hooks/use-focus-trap` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-focus-trap/src/index.ts`, `packages/hooks/use-focus-trap/tsup.config.ts`, `packages/hooks/use-focus-trap/vitest.setup.ts`, `packages/hooks/use-focus-trap/vitest.config.ts`, `packages/hooks/use-focus-trap/src/types.ts`, `packages/hooks/use-focus-trap/src/utils.ts`.

Selected declarations and module names in source order include `FocusTarget`, `UseFocusTrapOptions`, `UseFocusTrapRef`, `FOCUSABLE_SELECTOR`, `isHidden`, `isFocusable`, `getFocusableElements`, `resolveFocusTarget`, `useFocusTrap`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-focus-trap"] --> N2["package.json"] --> N3["@usefy/use-focus-trap"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-isomorphic-layout-effect`, `@usefy/use-latest`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`, `@usefy/spotlight-tour`.

Declared dependencies include `@usefy/use-isomorphic-layout-effect`, `@usefy/use-latest`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-focus-trap"] --> N2["@usefy/use-isomorphic-layout-effect"]
```

## Read the implementation

Source `usefy/packages/hooks/use-focus-trap/src/index.ts:1`

```ts
export { useFocusTrap } from "./useFocusTrap";
export type {
  UseFocusTrapOptions,
  UseFocusTrapRef,
```

Source `usefy/packages/hooks/use-focus-trap/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-focus-trap/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-focus-trap/src/useFocusTrap.test.tsx`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `test:coverage`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-focus-trap`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](32-usefy-use-focus-within.md)
