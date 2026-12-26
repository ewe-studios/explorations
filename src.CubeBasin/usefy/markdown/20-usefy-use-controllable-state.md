# @usefy/use-controllable-state

A React hook for controlled/uncontrolled state — the controllable state primitive every component library needs

Source `usefy/packages/hooks/use-controllable-state/package.json:1`. This page covers `packages/hooks/use-controllable-state` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-controllable-state/src/index.ts`, `packages/hooks/use-controllable-state/tsup.config.ts`, `packages/hooks/use-controllable-state/vitest.setup.ts`, `packages/hooks/use-controllable-state/vitest.config.ts`, `packages/hooks/use-controllable-state/src/types.ts`, `packages/hooks/use-controllable-state/src/utils.ts`.

Selected declarations and module names in source order include `UseControllableStateOptions`, `UseControllableStateReturn`, `isUpdater`, `useCallbackRef`, `useControllableState`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-controllable-state"] --> N2["package.json"] --> N3["@usefy/use-controllable-state"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`, `@usefy/use-pagination`, `@usefy/json-viewer`, `@usefy/qr-scanner`, `@usefy/spotlight-tour`, `@usefy/virtual-keyboard`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-controllable-state"]
```

## Read the implementation

Source `usefy/packages/hooks/use-controllable-state/src/index.ts:1`

```ts
export { useControllableState } from "./useControllableState";
export type {
  UseControllableStateOptions,
  UseControllableStateReturn,
```

Source `usefy/packages/hooks/use-controllable-state/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-controllable-state/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-controllable-state/src/useControllableState.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-controllable-state`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](21-usefy-use-cookie.md)
