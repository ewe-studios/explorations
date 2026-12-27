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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-media-query/src/types.ts` · 3 matches
- `packages/hooks/use-media-query/src/utils.ts` · 2 matches
- `packages/hooks/use-media-query/src/useMediaQuery.test.ts` · 2 matches
- `packages/hooks/use-media-query/src/useMediaQuery.ts` · 1 matches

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
