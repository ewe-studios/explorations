# @usefy/use-isomorphic-layout-effect

An SSR-safe useLayoutEffect that falls back to useEffect on the server

Source `usefy/packages/hooks/use-isomorphic-layout-effect/package.json:1`. This page covers `packages/hooks/use-isomorphic-layout-effect` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-isomorphic-layout-effect/src/index.ts`, `packages/hooks/use-isomorphic-layout-effect/tsup.config.ts`, `packages/hooks/use-isomorphic-layout-effect/vitest.setup.ts`, `packages/hooks/use-isomorphic-layout-effect/vitest.config.ts`, `packages/hooks/use-isomorphic-layout-effect/src/useIsomorphicLayoutEffect.ts`.

Selected declarations and module names in source order include `useIsomorphicLayoutEffect`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-isomorphic-layout-effect"] --> N2["package.json"] --> N3["@usefy/use-isomorphic-layout-effect"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/confetti`, `@usefy/hooks`, `@usefy/use-focus-trap`, `@usefy/use-scroll-lock`, `@usefy/use-scroll-position`, `@usefy/json-viewer`, `@usefy/qr-code`, `@usefy/qr-scanner`, `@usefy/scroll-progress`, `@usefy/signature-pad`, `@usefy/spotlight-tour`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-isomorphic-layout-effect"]
```

## Read the implementation

Source `usefy/packages/hooks/use-isomorphic-layout-effect/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-isomorphic-layout-effect/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

Source `usefy/packages/hooks/use-isomorphic-layout-effect/vitest.config.ts:1`

```ts
import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
```

## Verification

Start with `packages/hooks/use-isomorphic-layout-effect/src/useIsomorphicLayoutEffect.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-isomorphic-layout-effect`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](45-usefy-use-key-press.md)
