# @usefy/use-media-query

A React hook for matching CSS media queries with matchMedia and SSR support

Source `usefy/packages/hooks/use-media-query/package.json:1`. This page covers `packages/hooks/use-media-query` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-media-query/src/index.ts`, `packages/hooks/use-media-query/tsup.config.ts`, `packages/hooks/use-media-query/vitest.setup.ts`, `packages/hooks/use-media-query/vitest.config.ts`, `packages/hooks/use-media-query/src/types.ts`, `packages/hooks/use-media-query/src/utils.ts`.

Selected declarations and module names in source order include `UseMediaQueryOptions`, `isMatchMediaSupported`, `getMatches`, `useMediaQuery`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-media-query"] --> N2["package.json"] --> N3["@usefy/use-media-query"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-media-query"]
```

## Read the implementation

Source `usefy/packages/hooks/use-media-query/src/index.ts:1`

```ts
export { useMediaQuery } from "./useMediaQuery";
export type { UseMediaQueryOptions } from "./types";
export { isMatchMediaSupported, getMatches } from "./utils";
```

Source `usefy/packages/hooks/use-media-query/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-media-query/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-media-query/src/useMediaQuery.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-media-query`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](53-usefy-use-memory-monitor.md)
