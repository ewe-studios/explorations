# @usefy/use-hotkeys

A React hook for high-level keyboard shortcuts — combos, sequences, the cross-platform mod alias, scoping, and an input-field guard

Source `usefy/packages/hooks/use-hotkeys/package.json:1`. This page covers `packages/hooks/use-hotkeys` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-hotkeys/src/index.ts`, `packages/hooks/use-hotkeys/tsup.config.ts`, `packages/hooks/use-hotkeys/vitest.setup.ts`, `packages/hooks/use-hotkeys/vitest.config.ts`, `packages/hooks/use-hotkeys/src/types.ts`, `packages/hooks/use-hotkeys/src/utils.ts`.

Selected declarations and module names in source order include `Hotkey`, `HotkeyTarget`, `HotkeyMatch`, `HotkeyHandler`, `ParsedChord`, `ParsedHotkey`, `UseHotkeysOptions`, `isHotkeysSupported`, `isMacPlatform`, `MODIFIER_KEY_NAMES`, `normalizeKeyToken`, `parseCombo`, `parseHotkey`, `eventToChord`, `chordMatches`, `isEditableTarget`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-hotkeys"] --> N2["package.json"] --> N3["@usefy/use-hotkeys"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-event-listener`, `@usefy/use-latest`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`, `@usefy/spotlight-tour`.

Declared dependencies include `@usefy/use-event-listener`, `@usefy/use-latest`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-hotkeys"] --> N2["@usefy/use-event-listener"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [usefy / @usefy/use-event-listener](30-usefy-use-event-listener.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-latest](46-usefy-use-latest.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/spotlight-tour](15-usefy-spotlight-tour.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 13 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-hotkeys/src/types.ts` · 24 matches
- `packages/hooks/use-hotkeys/src/utils.ts` · 13 matches
- `packages/hooks/use-hotkeys/src/useHotkeys.ts` · 1 matches
- `packages/hooks/use-hotkeys/src/useHotkeys.test.ts` · 1 matches

## Read the implementation

Source `usefy/packages/hooks/use-hotkeys/src/index.ts:1`

```ts
export { useHotkeys } from "./useHotkeys";
export type {
  Hotkey,
  HotkeyTarget,
```

Source `usefy/packages/hooks/use-hotkeys/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-hotkeys/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-hotkeys/src/useHotkeys.test.ts`, `packages/hooks/use-hotkeys/src/utils.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-hotkeys`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](36-usefy-use-hover.md)
