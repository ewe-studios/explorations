# @usefy/use-merged-refs

A React hook to merge multiple refs (callback or object) into one — essential for forwardRef components

Source `usefy/packages/hooks/use-merged-refs/package.json:1`. This page covers `packages/hooks/use-merged-refs` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-merged-refs/src/index.ts`, `packages/hooks/use-merged-refs/tsup.config.ts`, `packages/hooks/use-merged-refs/vitest.setup.ts`, `packages/hooks/use-merged-refs/vitest.config.ts`, `packages/hooks/use-merged-refs/src/types.ts`, `packages/hooks/use-merged-refs/src/utils.ts`.

Selected declarations and module names in source order include `PossibleRef`, `RefCleanup`, `setRef`, `mergeRefs`, `useMergedRefs`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-merged-refs"] --> N2["package.json"] --> N3["@usefy/use-merged-refs"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/web`, `@usefy/hooks`, `@usefy/json-viewer`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-merged-refs"]
```

## Read the implementation

Source `usefy/packages/hooks/use-merged-refs/src/index.ts:1`

```ts
export { useMergedRefs } from "./useMergedRefs";
export { mergeRefs, setRef } from "./utils";
export type { PossibleRef, RefCleanup } from "./types";
```

Source `usefy/packages/hooks/use-merged-refs/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-merged-refs/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-merged-refs/src/useMergedRefs.test.tsx`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-merged-refs`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](55-usefy-use-mount.md)
