# @usefy/use-dark-mode

A React hook for dark mode with system detection, persistence, and DOM class/attribute

Source `usefy/packages/hooks/use-dark-mode/package.json:1`. This page covers `packages/hooks/use-dark-mode` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-dark-mode/src/index.ts`, `packages/hooks/use-dark-mode/tsup.config.ts`, `packages/hooks/use-dark-mode/vitest.setup.ts`, `packages/hooks/use-dark-mode/vitest.config.ts`, `packages/hooks/use-dark-mode/src/types.ts`, `packages/hooks/use-dark-mode/src/utils.ts`.

Selected declarations and module names in source order include `DarkModeMode`, `UseDarkModeOptions`, `UseDarkModeReturn`, `isBrowser`, `prefersDark`, `resolveIsDark`, `readStoredMode`, `writeStoredMode`, `applyTheme`, `useDarkMode`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-dark-mode"] --> N2["package.json"] --> N3["@usefy/use-dark-mode"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/web`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-dark-mode"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/web](04-usefy-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-dark-mode/src/types.ts` · 14 matches
- `packages/hooks/use-dark-mode/src/utils.ts` · 7 matches
- `packages/hooks/use-dark-mode/src/useDarkMode.ts` · 2 matches
- `packages/hooks/use-dark-mode/src/useDarkMode.test.ts` · 2 matches

## Read the implementation

Source `usefy/packages/hooks/use-dark-mode/src/index.ts:1`

```ts
export { useDarkMode } from "./useDarkMode";
export type {
  DarkModeMode,
  UseDarkModeOptions,
```

Source `usefy/packages/hooks/use-dark-mode/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-dark-mode/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-dark-mode/src/useDarkMode.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-dark-mode`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](25-usefy-use-debounce-callback.md)
