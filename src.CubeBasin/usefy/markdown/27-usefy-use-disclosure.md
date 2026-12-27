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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-disclosure/src/types.ts` · 8 matches
- `packages/hooks/use-disclosure/src/utils.ts` · 1 matches
- `packages/hooks/use-disclosure/src/useDisclosure.ts` · 1 matches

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
