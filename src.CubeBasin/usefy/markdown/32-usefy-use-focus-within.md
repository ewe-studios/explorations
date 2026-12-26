# @usefy/use-focus-within

A React hook that tracks whether keyboard focus is anywhere within a subtree — focusin/focusout based, SSR-safe, with onFocus/onBlur edge callbacks

Source `usefy/packages/hooks/use-focus-within/package.json:1`. This page covers `packages/hooks/use-focus-within` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-focus-within/src/index.ts`, `packages/hooks/use-focus-within/tsup.config.ts`, `packages/hooks/use-focus-within/vitest.setup.ts`, `packages/hooks/use-focus-within/vitest.config.ts`, `packages/hooks/use-focus-within/src/types.ts`, `packages/hooks/use-focus-within/src/utils.ts`.

Selected declarations and module names in source order include `UseFocusWithinOptions`, `UseFocusWithinRef`, `UseFocusWithinReturn`, `isFocusInside`, `useFocusWithin`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-focus-within"] --> N2["package.json"] --> N3["@usefy/use-focus-within"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-latest`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.

Declared dependencies include `@usefy/use-latest`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-focus-within"] --> N2["@usefy/use-latest"]
```

## Read the implementation

Source `usefy/packages/hooks/use-focus-within/src/index.ts:1`

```ts
export { useFocusWithin } from "./useFocusWithin";
export type {
  UseFocusWithinOptions,
  UseFocusWithinRef,
```

Source `usefy/packages/hooks/use-focus-within/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-focus-within/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-focus-within/src/useFocusWithin.test.tsx`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `test:coverage`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-focus-within`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](33-usefy-use-geolocation.md)
