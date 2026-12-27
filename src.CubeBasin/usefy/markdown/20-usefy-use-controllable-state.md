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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/json-viewer](08-usefy-json-viewer.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/qr-scanner](12-usefy-qr-scanner.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/spotlight-tour](15-usefy-spotlight-tour.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-pagination](61-usefy-use-pagination.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/virtual-keyboard](16-usefy-virtual-keyboard.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-controllable-state/src/types.ts` · 5 matches
- `packages/hooks/use-controllable-state/src/utils.ts` · 2 matches
- `packages/hooks/use-controllable-state/src/useControllableState.ts` · 1 matches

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
