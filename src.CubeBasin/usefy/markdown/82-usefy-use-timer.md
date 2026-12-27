# @usefy/use-timer

A React hook for managing countdown timers with precision and control

Source `usefy/packages/hooks/use-timer/package.json:1`. This page covers `packages/hooks/use-timer` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-timer/src/index.ts`, `packages/hooks/use-timer/tsup.config.ts`, `packages/hooks/use-timer/vitest.setup.ts`, `packages/hooks/use-timer/vitest.config.ts`, `packages/hooks/use-timer/src/types.ts`, `packages/hooks/use-timer/src/useTimer.ts`.

Selected declarations and module names in source order include `TimeFormat`, `TimeFormatter`, `TimerStatus`, `UseTimerOptions`, `UseTimerReturn`, `ms`, `useTimer`, `TimeUnit`, `toMs`, `fromMs`, `DecomposedTime`, `decompose`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-timer"] --> N2["package.json"] --> N3["@usefy/use-timer"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-timer"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 16 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-timer/src/types.ts` · 32 matches
- `packages/hooks/use-timer/src/utils/timeUtils.ts` · 10 matches
- `packages/hooks/use-timer/src/utils/formatUtils.ts` · 2 matches
- `packages/hooks/use-timer/src/useTimer.ts` · 2 matches

## Read the implementation

Source `usefy/packages/hooks/use-timer/src/index.ts:2`

```ts
export { useTimer, ms } from "./useTimer";

// Types
export type {
```

Source `usefy/packages/hooks/use-timer/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-timer/vitest.config.ts:1`

```ts
import { defineConfig } from "vitest/config";
import react from "@vitejs/plugin-react";

export default defineConfig({
```

## Verification

Start with `packages/hooks/use-timer/src/useTimer.test.ts`, `packages/hooks/use-timer/src/utils/formatUtils.test.ts`, `packages/hooks/use-timer/src/utils/timeUtils.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-timer`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](83-usefy-use-toggle.md)
