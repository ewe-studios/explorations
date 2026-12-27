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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [usefy / @usefy/use-latest](46-usefy-use-latest.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/virtual-keyboard](16-usefy-virtual-keyboard.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-long-press/src/types.ts` · 21 matches
- `packages/hooks/use-long-press/src/utils.ts` · 10 matches
- `packages/hooks/use-long-press/src/useLongPress.test.tsx` · 3 matches
- `packages/hooks/use-long-press/src/useLongPress.ts` · 1 matches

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
