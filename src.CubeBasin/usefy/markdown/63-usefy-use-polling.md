# @usefy/use-polling

A React hook to poll an async function on an interval — non-overlapping self-scheduling ticks, pause/resume, an enabled gate, and exponential backoff

Source `usefy/packages/hooks/use-polling/package.json:1`. This page covers `packages/hooks/use-polling` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-polling/src/index.ts`, `packages/hooks/use-polling/tsup.config.ts`, `packages/hooks/use-polling/vitest.setup.ts`, `packages/hooks/use-polling/vitest.config.ts`, `packages/hooks/use-polling/src/types.ts`, `packages/hooks/use-polling/src/utils.ts`.

Selected declarations and module names in source order include `BackoffOptions`, `BackoffFn`, `PollingBackoff`, `UsePollingOptions`, `UsePollingReturn`, `DEFAULT_POLLING_INTERVAL`, `computePollingDelay`, `usePolling`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-polling"] --> N2["package.json"] --> N3["@usefy/use-polling"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-async`, `@usefy/use-async-fn`, `@usefy/use-latest`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.

Declared dependencies include `@usefy/use-async`, `@usefy/use-async-fn`, `@usefy/use-latest`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-polling"] --> N2["@usefy/use-async"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [usefy / @usefy/use-async-fn](17-usefy-use-async-fn.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-async](18-usefy-use-async.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-latest](46-usefy-use-latest.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-polling/src/types.ts` · 20 matches
- `packages/hooks/use-polling/src/usePolling.test.ts` · 3 matches
- `packages/hooks/use-polling/src/utils.ts` · 2 matches
- `packages/hooks/use-polling/src/usePolling.ts` · 1 matches

## Read the implementation

Source `usefy/packages/hooks/use-polling/src/index.ts:1`

```ts
export { usePolling } from "./usePolling";
export { computePollingDelay, DEFAULT_POLLING_INTERVAL } from "./utils";
export type {
  UsePollingOptions,
```

Source `usefy/packages/hooks/use-polling/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-polling/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-polling/src/usePolling.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `test:coverage`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-polling`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](64-usefy-use-preferred-color-scheme.md)
