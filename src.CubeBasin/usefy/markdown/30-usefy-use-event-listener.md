# @usefy/use-event-listener

A React hook for adding event listeners to DOM elements with automatic cleanup

Source `usefy/packages/hooks/use-event-listener/package.json:1`. This page covers `packages/hooks/use-event-listener` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-event-listener/src/index.ts`, `packages/hooks/use-event-listener/tsup.config.ts`, `packages/hooks/use-event-listener/vitest.setup.ts`, `packages/hooks/use-event-listener/vitest.config.ts`, `packages/hooks/use-event-listener/src/useEventListener.ts`.

Selected declarations and module names in source order include `UseEventListenerOptions`, `EventTargetType`, `isRefObject`, `getTargetElement`, `useEventListener`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-event-listener"] --> N2["package.json"] --> N3["@usefy/use-event-listener"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`, `@usefy/use-hotkeys`, `@usefy/json-viewer`, `@usefy/qr-scanner`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-event-listener"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/json-viewer](08-usefy-json-viewer.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/qr-scanner](12-usefy-qr-scanner.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-hotkeys](35-usefy-use-hotkeys.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-event-listener/src/useEventListener.ts` · 10 matches

## Read the implementation

Source `usefy/packages/hooks/use-event-listener/src/index.ts:1`

```ts
export { useEventListener } from "./useEventListener";
export type {
  UseEventListenerOptions,
  EventTargetType,
```

Source `usefy/packages/hooks/use-event-listener/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-event-listener/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-event-listener/src/useEventListener.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-event-listener`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](31-usefy-use-focus-trap.md)
