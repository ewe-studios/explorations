# @usefy/memory-monitor

React component for real-time browser memory monitoring with slide-in panel UI

Source `usefy/packages/memory-monitor/package.json:1`. This page covers `packages/memory-monitor` at `aad13425f300`.

## Where the code lives

`packages/memory-monitor/src/index.ts`, `packages/memory-monitor/src/hooks/index.ts`, `packages/memory-monitor/src/utils/index.ts`, `packages/memory-monitor/src/components/Panel/index.ts`, `packages/memory-monitor/src/components/Alerts/index.ts`, `packages/memory-monitor/src/components/Controls/index.ts`.

Selected declarations and module names in source order include `createMockPerformanceMemory`, `mockSupportedBrowser`, `mockUnsupportedBrowser`, `ResizeObserverMock`, `PanelMode`, `PanelPosition`, `ThemeSetting`, `PanelTab`, `LeakSensitivity`, `TriggerPosition`, `SnapshotScheduleInterval`, `SnapshotSettings`, `PanelSettings`, `PanelState`, `LeakProbabilityFactors`, `SnapshotGCAnalysis`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/memory-monitor"] --> N2["package.json"] --> N3["@usefy/memory-monitor"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-memory-monitor`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/web`.

Declared dependencies include `@usefy/use-memory-monitor`, `clsx`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/memory-monitor"] --> N2["@usefy/use-memory-monitor"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [usefy / @usefy/use-memory-monitor](53-usefy-use-memory-monitor.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/web](04-usefy-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 83 tracked paths outside nested package directories. The index found declarations in 36. The following files have the most matches. Counts include fields and test helpers.

- `packages/memory-monitor/src/types.ts` · 142 matches
- `packages/memory-monitor/src/utils/reportGenerator.ts` · 64 matches
- `packages/memory-monitor/src/MemoryMonitor.tsx` · 35 matches
- `packages/memory-monitor/src/constants.ts` · 34 matches

## Read the implementation

Source `usefy/packages/memory-monitor/src/index.ts:2`

```ts
export { MemoryMonitor } from "./MemoryMonitor";

// Backwards compatibility alias
export { MemoryMonitor as MemoryMonitorPanel } from "./MemoryMonitor";
```

Source `usefy/packages/memory-monitor/src/hooks/index.ts:1`

```ts
export { useKeyboardShortcut, useEscapeKey } from "./useKeyboardShortcut";
export { usePanelState } from "./usePanelState";
export type { UsePanelStateOptions, UsePanelStateReturn } from "./usePanelState";
export { useSettings } from "./useSettings";
```

Source `usefy/packages/memory-monitor/src/utils/index.ts:1`

```ts
export {
  isBrowser,
  safeGetItem,
  safeSetItem,
```

## Verification

Start with `packages/memory-monitor/src/MemoryMonitor.test.tsx`, `packages/memory-monitor/src/MemoryMonitorHeadless.test.tsx`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`, `generate:mock-reports`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/memory-monitor`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](10-usefy-network-indicator.md)
