# @usefy/use-copy-to-clipboard

A React hook for copying text to clipboard with fallback support

Source `usefy/packages/hooks/use-copy-to-clipboard/package.json:1`. This page covers `packages/hooks/use-copy-to-clipboard` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-copy-to-clipboard/src/index.ts`, `packages/hooks/use-copy-to-clipboard/tsup.config.ts`, `packages/hooks/use-copy-to-clipboard/vitest.setup.ts`, `packages/hooks/use-copy-to-clipboard/vitest.config.ts`, `packages/hooks/use-copy-to-clipboard/src/useCopyToClipboard.ts`.

Selected declarations and module names in source order include `UseCopyToClipboardOptions`, `CopyFn`, `UseCopyToClipboardReturn`, `useCopyToClipboard`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-copy-to-clipboard"] --> N2["package.json"] --> N3["@usefy/use-copy-to-clipboard"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/web`, `@usefy/hooks`, `@usefy/json-viewer`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-copy-to-clipboard"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/json-viewer](08-usefy-json-viewer.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/web](04-usefy-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 10 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-copy-to-clipboard/src/useCopyToClipboard.ts` · 8 matches

## Read the implementation

Source `usefy/packages/hooks/use-copy-to-clipboard/src/index.ts:1`

```ts
export {
  useCopyToClipboard,
  type UseCopyToClipboardOptions,
  type UseCopyToClipboardReturn,
```

Source `usefy/packages/hooks/use-copy-to-clipboard/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-copy-to-clipboard/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-copy-to-clipboard/src/useCopyToClipboard.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-copy-to-clipboard`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](23-usefy-use-counter.md)
