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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-key-press/src/types.ts` · 24 matches
- `packages/hooks/use-key-press/src/utils.ts` · 15 matches
- `packages/hooks/use-key-press/src/useKeyPress.ts` · 4 matches
- `packages/hooks/use-key-press/src/useKeyPress.test.ts` · 1 matches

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
