# @usefy/json-viewer

Virtualized JSON tree viewer for React — bounded DOM at any payload size via a lazy order-statistic index, chunked search, and a zero-dependency headless core

Source `usefy/packages/json-viewer/package.json:1`. This page covers `packages/json-viewer` at `aad13425f300`.

## Where the code lives

`packages/json-viewer/src/index.ts`, `packages/json-viewer/tsup.config.ts`, `packages/json-viewer/vitest.setup.ts`, `packages/json-viewer/vitest.config.ts`, `packages/json-viewer/src/cx.ts`, `packages/json-viewer/src/Row.tsx`.

Selected declarations and module names in source order include `cx`, `RowProps`, `Row`, `JsonKind`, `PathSegment`, `JsonPath`, `PathFormat`, `JsonRow`, `JsonTreeOptions`, `ExpandRefusal`, `ExpandResult`, `JsonTreeModel`, `JsonSearchOptions`, `JsonSearchProgress`, `JsonSearchResult`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/json-viewer"] --> N2["package.json"] --> N3["@usefy/json-viewer"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-controllable-state`, `@usefy/use-copy-to-clipboard`, `@usefy/use-debounce-callback`, `@usefy/use-event-callback`, `@usefy/use-event-listener`, `@usefy/use-isomorphic-layout-effect`, `@usefy/use-merged-refs`, `@usefy/use-on-click-outside`, `@usefy/use-raf-state`, `@usefy/use-resize-observer`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/web`.

Declared dependencies include `@usefy/use-controllable-state`, `@usefy/use-copy-to-clipboard`, `@usefy/use-debounce-callback`, `@usefy/use-event-callback`, `@usefy/use-event-listener`, `@usefy/use-isomorphic-layout-effect`, `@usefy/use-merged-refs`, `@usefy/use-on-click-outside`, `@usefy/use-raf-state`, `@usefy/use-resize-observer`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/json-viewer"] --> N2["@usefy/use-controllable-state"]
```

## Read the implementation

Source `usefy/packages/json-viewer/src/index.ts:10`

```ts
export { JsonViewer } from "./JsonViewer";
export type { JsonViewerProps, JsonViewerController } from "./JsonViewer";
export { useJsonTree } from "./useJsonTree";
export type { UseJsonTreeOptions, UseJsonTreeReturn } from "./useJsonTree";
```

Source `usefy/packages/json-viewer/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";
import postcss from "postcss";
import autoprefixer from "autoprefixer";
import * as sass from "sass";
```

Source `usefy/packages/json-viewer/vitest.setup.ts:1`

```ts
import { afterEach, vi } from "vitest";

// The engine suite (src/model, src/search) is pure — no DOM, no timers, no
// globals — while the React suite mounts into jsdom. This setup stays minimal
```

## Verification

Start with `packages/json-viewer/src/JsonViewer.test.tsx`, `packages/json-viewer/src/build.test.ts`, `packages/json-viewer/src/model/order.test.ts`, `packages/json-viewer/src/model/path.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `bench`, `size`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/json-viewer`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](09-usefy-memory-monitor.md)
