# @usefy/use-hover

A React hook for detecting hover state on elements

Source `usefy/packages/hooks/use-hover/package.json:1`. This page covers `packages/hooks/use-hover` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-hover/src/index.ts`, `packages/hooks/use-hover/tsup.config.ts`, `packages/hooks/use-hover/vitest.setup.ts`, `packages/hooks/use-hover/vitest.config.ts`, `packages/hooks/use-hover/src/types.ts`, `packages/hooks/use-hover/src/utils.ts`.

Selected declarations and module names in source order include `HoverDelayConfig`, `OnHoverChangeCallback`, `UseHoverOptions`, `UseHoverReturn`, `isHoverSupported`, `NormalizedDelay`, `normalizeDelay`, `createNoopRef`, `useHover`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-hover"] --> N2["package.json"] --> N3["@usefy/use-hover"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/web`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-hover"]
```

## Read the implementation

Source `usefy/packages/hooks/use-hover/src/index.ts:1`

```ts
export { useHover } from "./useHover";
export type {
  UseHoverOptions,
  UseHoverReturn,
```

Source `usefy/packages/hooks/use-hover/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-hover/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-hover/src/useHover.test.ts`, `packages/hooks/use-hover/src/useHover.types.test.tsx`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-hover`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](37-usefy-use-idle.md)
