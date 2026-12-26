# @usefy/use-long-press

A React hook for long-press gestures with a time threshold and movement cancellation — mouse and touch, with onStart/onFinish/onCancel callbacks

Source `usefy/packages/hooks/use-long-press/package.json:1`. This page covers `packages/hooks/use-long-press` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-long-press/src/index.ts`, `packages/hooks/use-long-press/tsup.config.ts`, `packages/hooks/use-long-press/vitest.setup.ts`, `packages/hooks/use-long-press/vitest.config.ts`, `packages/hooks/use-long-press/src/types.ts`, `packages/hooks/use-long-press/src/utils.ts`.

Selected declarations and module names in source order include `LongPressEvent`, `LongPressCallback`, `LongPressCancelReason`, `LongPressCancelMeta`, `UseLongPressOptions`, `UseLongPressHandlers`, `UseLongPressReturn`, `DEFAULT_THRESHOLD`, `DEFAULT_MOVE_THRESHOLD`, `TOUCH_MOUSE_GUARD_MS`, `Position`, `isTouchEvent`, `getPositionFromEvent`, `getDistance`, `now`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-long-press"] --> N2["package.json"] --> N3["@usefy/use-long-press"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-latest`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`, `@usefy/virtual-keyboard`.

Declared dependencies include `@usefy/use-latest`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-long-press"] --> N2["@usefy/use-latest"]
```

## Read the implementation

Source `usefy/packages/hooks/use-long-press/src/index.ts:1`

```ts
export { useLongPress } from "./useLongPress";
export type {
  LongPressEvent,
  LongPressCallback,
```

Source `usefy/packages/hooks/use-long-press/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-long-press/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-long-press/src/useLongPress.test.tsx`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `test:coverage`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-long-press`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](50-usefy-use-map.md)
