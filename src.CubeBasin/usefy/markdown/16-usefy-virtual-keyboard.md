# @usefy/virtual-keyboard

React on-screen virtual keyboard with a declarative layout engine, headless hook, and enterprise a11y

Source `usefy/packages/virtual-keyboard/package.json:1`. This page covers `packages/virtual-keyboard` at `aad13425f300`.

## Where the code lives

`packages/virtual-keyboard/src/index.ts`, `packages/virtual-keyboard/tsup.config.ts`, `packages/virtual-keyboard/vitest.setup.ts`, `packages/virtual-keyboard/vitest.config.ts`, `packages/virtual-keyboard/src/types.ts`, `packages/virtual-keyboard/src/hangul.ts`.

Selected declarations and module names in source order include `KeyDefinition`, `KeyAction`, `KeyboardLayout`, `ResolvedLayout`, `ResolvedKey`, `VirtualKeyEvent`, `KeyboardModifiers`, `Composer`, `ComposerState`, `ComposerResult`, `UseVirtualKeyboardOptions`, `UseVirtualKeyboardReturn`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/virtual-keyboard"] --> N2["package.json"] --> N3["@usefy/virtual-keyboard"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-controllable-state`, `@usefy/use-long-press`, `@usefy/use-on-click-outside`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/web`.

Declared dependencies include `@usefy/use-controllable-state`, `@usefy/use-long-press`, `@usefy/use-on-click-outside`, `clsx`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/virtual-keyboard"] --> N2["@usefy/use-controllable-state"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [usefy / @usefy/use-controllable-state](20-usefy-use-controllable-state.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-long-press](49-usefy-use-long-press.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-on-click-outside](59-usefy-use-on-click-outside.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/web](04-usefy-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 57 tracked paths outside nested package directories. The index found declarations in 37. The following files have the most matches. Counts include fields and test helpers.

- `packages/virtual-keyboard/src/types.ts` · 79 matches
- `packages/virtual-keyboard/src/VirtualKeyboard.tsx` · 26 matches
- `packages/virtual-keyboard/src/composer/hangul.ts` · 22 matches
- `packages/virtual-keyboard/src/engine/applyKey.ts` · 18 matches

## Read the implementation

Source `usefy/packages/virtual-keyboard/src/index.ts:6`

```ts
export { VirtualKeyboard } from "./VirtualKeyboard";
export type {
  VirtualKeyboardProps,
  VirtualKeyboardClassNames,
```

Source `usefy/packages/virtual-keyboard/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";
import postcss from "postcss";
import autoprefixer from "autoprefixer";
import * as sass from "sass";
```

Source `usefy/packages/virtual-keyboard/vitest.setup.ts:1`

```ts
import { expect, afterEach, vi } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/virtual-keyboard/src/VirtualKeyboard.test.tsx`, `packages/virtual-keyboard/src/composer/hangul.test.ts`, `packages/virtual-keyboard/src/composer/identity.test.ts`, `packages/virtual-keyboard/src/constants.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/virtual-keyboard`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](17-usefy-use-async-fn.md)
