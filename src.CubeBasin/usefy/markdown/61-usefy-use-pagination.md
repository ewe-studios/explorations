# @usefy/use-pagination

A React hook for pagination state — controlled/uncontrolled current page, page count, range, and an ellipsis-aware page-number model

Source `usefy/packages/hooks/use-pagination/package.json:1`. This page covers `packages/hooks/use-pagination` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-pagination/src/index.ts`, `packages/hooks/use-pagination/tsup.config.ts`, `packages/hooks/use-pagination/vitest.setup.ts`, `packages/hooks/use-pagination/vitest.config.ts`, `packages/hooks/use-pagination/src/types.ts`, `packages/hooks/use-pagination/src/utils.ts`.

Selected declarations and module names in source order include `UsePaginationOptions`, `PaginationItemType`, `PaginationItem`, `PaginationRange`, `UsePaginationReturn`, `toSafeInt`, `getPageCount`, `clampPage`, `BuildPaginationRangeParams`, `buildPaginationRange`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-pagination"] --> N2["package.json"] --> N3["@usefy/use-pagination"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-controllable-state`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.

Declared dependencies include `@usefy/use-controllable-state`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-pagination"] --> N2["@usefy/use-controllable-state"]
```

## Read the implementation

Source `usefy/packages/hooks/use-pagination/src/index.ts:1`

```ts
export { usePagination } from "./usePagination";
export type {
  UsePaginationOptions,
  UsePaginationReturn,
```

Source `usefy/packages/hooks/use-pagination/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-pagination/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-pagination/src/usePagination.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-pagination`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](62-usefy-use-permission.md)
