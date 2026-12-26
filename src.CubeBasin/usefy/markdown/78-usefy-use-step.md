# @usefy/use-step

A React hook for multi-step navigation (wizards, forms, carousels)

Source `usefy/packages/hooks/use-step/package.json:1`. This page covers `packages/hooks/use-step` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-step/src/index.ts`, `packages/hooks/use-step/tsup.config.ts`, `packages/hooks/use-step/vitest.setup.ts`, `packages/hooks/use-step/vitest.config.ts`, `packages/hooks/use-step/src/types.ts`, `packages/hooks/use-step/src/useStep.ts`.

Selected declarations and module names in source order include `StepUpdater`, `UseStepControls`, `UseStepReturn`, `useStep`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-step"] --> N2["package.json"] --> N3["@usefy/use-step"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-step"]
```

## Read the implementation

Source `usefy/packages/hooks/use-step/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-step/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

Source `usefy/packages/hooks/use-step/vitest.config.ts:1`

```ts
import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
```

## Verification

Start with `packages/hooks/use-step/src/useStep.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-step`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](79-usefy-use-throttle-callback.md)
