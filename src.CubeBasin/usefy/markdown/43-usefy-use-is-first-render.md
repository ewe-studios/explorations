# @usefy/use-is-first-render

A React hook that returns true only on the first render

Source `usefy/packages/hooks/use-is-first-render/package.json:1`. This page covers `packages/hooks/use-is-first-render` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-is-first-render/src/index.ts`, `packages/hooks/use-is-first-render/tsup.config.ts`, `packages/hooks/use-is-first-render/vitest.setup.ts`, `packages/hooks/use-is-first-render/vitest.config.ts`, `packages/hooks/use-is-first-render/src/useIsFirstRender.ts`.

Selected declarations and module names in source order include `useIsFirstRender`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-is-first-render"] --> N2["package.json"] --> N3["@usefy/use-is-first-render"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-is-first-render"]
```

## Read the implementation

Source `usefy/packages/hooks/use-is-first-render/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-is-first-render/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

Source `usefy/packages/hooks/use-is-first-render/vitest.config.ts:1`

```ts
import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
```

## Verification

Start with `packages/hooks/use-is-first-render/src/useIsFirstRender.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-is-first-render`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](44-usefy-use-isomorphic-layout-effect.md)
