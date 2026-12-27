# @usefy/use-memory-monitor

A React hook for real-time browser memory monitoring with leak detection

Source `usefy/packages/hooks/use-memory-monitor/package.json:1`. This page covers `packages/hooks/use-memory-monitor` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-memory-monitor/src/index.ts`, `packages/hooks/use-memory-monitor/src/utils/index.ts`, `packages/hooks/use-memory-monitor/tsup.config.ts`, `packages/hooks/use-memory-monitor/vitest.setup.ts`, `packages/hooks/use-memory-monitor/vitest.config.ts`, `packages/hooks/use-memory-monitor/src/store.ts`.

Selected declarations and module names in source order include `createMockPerformanceMemory`, `mockSupportedBrowser`, `mockUnsupportedBrowser`, `mockMeasureUserAgentSpecificMemory`, `mockSecureContext`, `mockCrossOriginIsolated`, `resetPerformanceMocks`, `MemoryStore`, `createStore`, `createSSRSafeStore`, `readMemoryFromAPI`, `countDOMNodes`, `estimateEventListeners`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-memory-monitor"] --> N2["package.json"] --> N3["@usefy/use-memory-monitor"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`, `@usefy/memory-monitor`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-memory-monitor"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/memory-monitor](09-usefy-memory-monitor.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 26 tracked paths outside nested package directories. The index found declarations in 11. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-memory-monitor/src/types.ts` · 148 matches
- `packages/hooks/use-memory-monitor/src/utils/circularBuffer.ts` · 23 matches
- `packages/hooks/use-memory-monitor/src/constants.ts` · 20 matches
- `packages/hooks/use-memory-monitor/src/utils/detection.ts` · 17 matches

## Read the implementation

Source `usefy/packages/hooks/use-memory-monitor/src/index.ts:2`

```ts
export { useMemoryMonitor } from "./useMemoryMonitor";

// Types
export type {
```

Source `usefy/packages/hooks/use-memory-monitor/src/utils/index.ts:2`

```ts
export {
  isServer,
  isClient,
  hasLegacyMemoryAPI,
```

Source `usefy/packages/hooks/use-memory-monitor/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

## Verification

Start with `packages/hooks/use-memory-monitor/src/store.test.ts`, `packages/hooks/use-memory-monitor/src/useMemoryMonitor.ssr.test.ts`, `packages/hooks/use-memory-monitor/src/useMemoryMonitor.test.ts`, `packages/hooks/use-memory-monitor/src/utils/circularBuffer.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `test:coverage`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-memory-monitor`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](54-usefy-use-merged-refs.md)
