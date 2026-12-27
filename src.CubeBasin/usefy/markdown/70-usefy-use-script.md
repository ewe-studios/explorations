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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-script/src/cache.ts` · 16 matches
- `packages/hooks/use-script/src/types.ts` · 7 matches
- `packages/hooks/use-script/src/useScript.test.ts` · 4 matches
- `packages/hooks/use-script/src/useScript.ts` · 2 matches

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
