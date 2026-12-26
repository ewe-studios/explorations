# @usefy/use-disclosure

A React hook for open/close/toggle state — modals, drawers, popovers, and accordions

Source `usefy/packages/hooks/use-disclosure/package.json:1`. This page covers `packages/hooks/use-disclosure` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-disclosure/src/index.ts`, `packages/hooks/use-disclosure/tsup.config.ts`, `packages/hooks/use-disclosure/vitest.setup.ts`, `packages/hooks/use-disclosure/vitest.config.ts`, `packages/hooks/use-disclosure/src/types.ts`, `packages/hooks/use-disclosure/src/utils.ts`.

Selected declarations and module names in source order include `UseDisclosureOptions`, `UseDisclosureHandlers`, `UseDisclosureReturn`, `useCallbackRef`, `useDisclosure`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-disclosure"] --> N2["package.json"] --> N3["@usefy/use-disclosure"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-disclosure"]
```

## Read the implementation

Source `usefy/packages/hooks/use-disclosure/src/index.ts:1`

```ts
export { useDisclosure } from "./useDisclosure";
export type {
  UseDisclosureOptions,
  UseDisclosureHandlers,
```

Source `usefy/packages/hooks/use-disclosure/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-disclosure/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-disclosure/src/useDisclosure.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-disclosure`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](28-usefy-use-document-title.md)
