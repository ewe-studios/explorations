# @usefy/use-preferred-color-scheme

A React hook for the user's preferred color scheme (prefers-color-scheme)

Source `usefy/packages/hooks/use-preferred-color-scheme/package.json:1`. This page covers `packages/hooks/use-preferred-color-scheme` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-preferred-color-scheme/src/index.ts`, `packages/hooks/use-preferred-color-scheme/tsup.config.ts`, `packages/hooks/use-preferred-color-scheme/vitest.setup.ts`, `packages/hooks/use-preferred-color-scheme/vitest.config.ts`, `packages/hooks/use-preferred-color-scheme/src/usePreferredColorScheme.ts`.

Selected declarations and module names in source order include `ColorScheme`, `UsePreferredColorSchemeOptions`, `usePreferredColorScheme`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-preferred-color-scheme"] --> N2["package.json"] --> N3["@usefy/use-preferred-color-scheme"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-preferred-color-scheme"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 10 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-preferred-color-scheme/src/usePreferredColorScheme.ts` · 7 matches
- `packages/hooks/use-preferred-color-scheme/src/usePreferredColorScheme.test.ts` · 2 matches

## Read the implementation

Source `usefy/packages/hooks/use-preferred-color-scheme/src/index.ts:1`

```ts
export { usePreferredColorScheme } from "./usePreferredColorScheme";
export type {
  ColorScheme,
  UsePreferredColorSchemeOptions,
```

Source `usefy/packages/hooks/use-preferred-color-scheme/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-preferred-color-scheme/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-preferred-color-scheme/src/usePreferredColorScheme.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-preferred-color-scheme`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](65-usefy-use-previous.md)
