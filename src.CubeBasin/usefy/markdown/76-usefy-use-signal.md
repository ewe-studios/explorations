# @usefy/use-signal

A React hook for event-driven communication between components

Source `usefy/packages/hooks/use-signal/package.json:1`. This page covers `packages/hooks/use-signal` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-signal/src/index.ts`, `packages/hooks/use-signal/tsup.config.ts`, `packages/hooks/use-signal/vitest.setup.ts`, `packages/hooks/use-signal/vitest.config.ts`, `packages/hooks/use-signal/src/store.ts`, `packages/hooks/use-signal/src/useSignal.ts`.

Selected declarations and module names in source order include `subscribe`, `getSnapshot`, `emit`, `getSubscriberCount`, `getEmitCount`, `getTimestamp`, `getData`, `clearAllSignals`, `SignalInfo`, `SignalOptions`, `UseSignalReturn`, `useSignal`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-signal"] --> N2["package.json"] --> N3["@usefy/use-signal"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-signal"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-signal/src/useSignal.ts` · 16 matches
- `packages/hooks/use-signal/src/store.ts` · 16 matches

## Read the implementation

Source `usefy/packages/hooks/use-signal/src/index.ts:1`

```ts
export {
  useSignal,
  type UseSignalReturn,
  type SignalOptions,
```

Source `usefy/packages/hooks/use-signal/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-signal/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-signal/src/useSignal.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-signal`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](77-usefy-use-stack.md)
