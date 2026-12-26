# @usefy/use-key-press

A React hook for detecting keyboard key presses, shortcuts, and combinations

Source `usefy/packages/hooks/use-key-press/package.json:1`. This page covers `packages/hooks/use-key-press` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-key-press/src/index.ts`, `packages/hooks/use-key-press/tsup.config.ts`, `packages/hooks/use-key-press/vitest.setup.ts`, `packages/hooks/use-key-press/vitest.config.ts`, `packages/hooks/use-key-press/src/types.ts`, `packages/hooks/use-key-press/src/utils.ts`.

Selected declarations and module names in source order include `KeyPressEventTarget`, `KeyPressPredicate`, `KeyPressTarget`, `KeyPressEventType`, `KeyPressMatchBy`, `UseKeyPressOptions`, `ParsedShortcut`, `isKeyPressSupported`, `isApplePlatform`, `normalizeKeyToken`, `parseShortcut`, `matchesShortcut`, `createMatcher`, `isEditableElement`, `resolveTarget`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-key-press"] --> N2["package.json"] --> N3["@usefy/use-key-press"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-key-press"]
```

## Read the implementation

Source `usefy/packages/hooks/use-key-press/src/index.ts:1`

```ts
export { useKeyPress } from "./useKeyPress";
export type {
  KeyPressTarget,
  KeyPressPredicate,
```

Source `usefy/packages/hooks/use-key-press/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-key-press/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-key-press/src/useKeyPress.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-key-press`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](46-usefy-use-latest.md)
