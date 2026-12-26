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
