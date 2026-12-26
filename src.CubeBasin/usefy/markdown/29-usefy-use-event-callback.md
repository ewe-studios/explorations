# @usefy/use-event-callback

A React hook returning a stable callback that always sees the latest props and state

Source `usefy/packages/hooks/use-event-callback/package.json:1`. This page covers `packages/hooks/use-event-callback` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-event-callback/src/index.ts`, `packages/hooks/use-event-callback/tsup.config.ts`, `packages/hooks/use-event-callback/vitest.setup.ts`, `packages/hooks/use-event-callback/vitest.config.ts`, `packages/hooks/use-event-callback/src/useEventCallback.ts`.

Selected declarations and module names in source order include `useEventCallback`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-event-callback"] --> N2["package.json"] --> N3["@usefy/use-event-callback"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`, `@usefy/json-viewer`, `@usefy/network-indicator`, `@usefy/qr-scanner`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-event-callback"]
```

## Read the implementation

Source `usefy/packages/hooks/use-event-callback/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-event-callback/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

Source `usefy/packages/hooks/use-event-callback/vitest.config.ts:1`

```ts
import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
```

## Verification

Start with `packages/hooks/use-event-callback/src/useEventCallback.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-event-callback`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](30-usefy-use-event-listener.md)
