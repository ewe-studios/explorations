# @usefy/use-object-state

A React hook for object state with immutable partial updates (patch/merge) and reset

Source `usefy/packages/hooks/use-object-state/package.json:1`. This page covers `packages/hooks/use-object-state` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-object-state/src/index.ts`, `packages/hooks/use-object-state/tsup.config.ts`, `packages/hooks/use-object-state/vitest.setup.ts`, `packages/hooks/use-object-state/vitest.config.ts`, `packages/hooks/use-object-state/src/types.ts`, `packages/hooks/use-object-state/src/useObjectState.ts`.

Selected declarations and module names in source order include `ObjectStateInitializer`, `ObjectStatePatch`, `ObjectStateReset`, `UseObjectStateReturn`, `useObjectState`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-object-state"] --> N2["package.json"] --> N3["@usefy/use-object-state"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-object-state"]
```

## Read the implementation

Source `usefy/packages/hooks/use-object-state/src/index.ts:1`

```ts
export { useObjectState } from "./useObjectState";
export type {
  ObjectStateInitializer,
  ObjectStatePatch,
```

Source `usefy/packages/hooks/use-object-state/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-object-state/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-object-state/src/useObjectState.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-object-state`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](59-usefy-use-on-click-outside.md)
