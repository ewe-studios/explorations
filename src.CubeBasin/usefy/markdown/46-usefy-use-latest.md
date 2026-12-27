# @usefy/use-latest

A React hook that returns a ref always holding the latest value

Source `usefy/packages/hooks/use-latest/package.json:1`. This page covers `packages/hooks/use-latest` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-latest/src/index.ts`, `packages/hooks/use-latest/tsup.config.ts`, `packages/hooks/use-latest/vitest.setup.ts`, `packages/hooks/use-latest/vitest.config.ts`, `packages/hooks/use-latest/src/useLatest.ts`.

Selected declarations and module names in source order include `useLatest`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-latest"] --> N2["package.json"] --> N3["@usefy/use-latest"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/confetti`, `@usefy/hooks`, `@usefy/use-async-fn`, `@usefy/use-async`, `@usefy/use-focus-trap`, `@usefy/use-focus-within`, `@usefy/use-hotkeys`, `@usefy/use-long-press`, `@usefy/use-polling`, `@usefy/use-scroll-position`, `@usefy/qr-code`, `@usefy/signature-pad`, `@usefy/spotlight-tour`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-latest"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/confetti](05-usefy-confetti.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/qr-code](11-usefy-qr-code.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/signature-pad](14-usefy-signature-pad.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/spotlight-tour](15-usefy-spotlight-tour.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-async-fn](17-usefy-use-async-fn.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-async](18-usefy-use-async.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-focus-trap](31-usefy-use-focus-trap.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-focus-within](32-usefy-use-focus-within.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-hotkeys](35-usefy-use-hotkeys.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-long-press](49-usefy-use-long-press.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-polling](63-usefy-use-polling.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-scroll-position](72-usefy-use-scroll-position.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 10 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-latest/src/useLatest.ts` · 1 matches

## Read the implementation

Source `usefy/packages/hooks/use-latest/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-latest/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

Source `usefy/packages/hooks/use-latest/vitest.config.ts:1`

```ts
import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
```

## Verification

Start with `packages/hooks/use-latest/src/useLatest.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-latest`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](47-usefy-use-list.md)
