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
