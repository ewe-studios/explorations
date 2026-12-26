# @usefy/use-script

A React hook for loading an external script with idle/loading/ready/error status, tag deduplication, and cleanup — SSR-safe and typed

Source `usefy/packages/hooks/use-script/package.json:1`. This page covers `packages/hooks/use-script` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-script/src/index.ts`, `packages/hooks/use-script/tsup.config.ts`, `packages/hooks/use-script/vitest.setup.ts`, `packages/hooks/use-script/vitest.config.ts`, `packages/hooks/use-script/src/cache.ts`, `packages/hooks/use-script/src/types.ts`.

Selected declarations and module names in source order include `getScriptStatus`, `subscribeToScript`, `__clearScriptRegistryForTests`, `ScriptStatus`, `UseScriptSource`, `UseScriptOptions`, `UseScriptReturn`, `useScript`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-script"] --> N2["package.json"] --> N3["@usefy/use-script"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-script"]
```

## Read the implementation

Source `usefy/packages/hooks/use-script/src/index.ts:1`

```ts
export { useScript } from "./useScript";
export { getScriptStatus } from "./cache";
export type {
  ScriptStatus,
```

Source `usefy/packages/hooks/use-script/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-script/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-script/src/useScript.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-script`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](71-usefy-use-scroll-lock.md)
