# @usefy/use-user-media

A React hook for camera and microphone streams — getUserMedia lifecycle, device switching, torch, and guaranteed teardown

Source `usefy/packages/hooks/use-user-media/package.json:1`. This page covers `packages/hooks/use-user-media` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-user-media/src/index.ts`, `packages/hooks/use-user-media/tsup.config.ts`, `packages/hooks/use-user-media/vitest.setup.ts`, `packages/hooks/use-user-media/vitest.config.ts`, `packages/hooks/use-user-media/src/types.ts`, `packages/hooks/use-user-media/src/utils.ts`.

Selected declarations and module names in source order include `UserMediaStatus`, `UserMediaErrorReason`, `UserMediaError`, `UseUserMediaOptions`, `UseUserMediaReturn`, `isUserMediaSupported`, `isEnumerationSupported`, `toUserMediaError`, `stopStream`, `withVideoPreferences`, `activeDeviceIdOf`, `supportsTorch`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-user-media"] --> N2["package.json"] --> N3["@usefy/use-user-media"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`, `@usefy/qr-scanner`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-user-media"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/qr-scanner](12-usefy-qr-scanner.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-user-media/src/types.ts` · 26 matches
- `packages/hooks/use-user-media/src/useUserMedia.test.ts` · 17 matches
- `packages/hooks/use-user-media/src/utils.ts` · 9 matches
- `packages/hooks/use-user-media/src/useUserMedia.ts` · 2 matches

## Read the implementation

Source `usefy/packages/hooks/use-user-media/src/index.ts:1`

```ts
export { useUserMedia } from "./useUserMedia";
export {
  activeDeviceIdOf,
  isEnumerationSupported,
```

Source `usefy/packages/hooks/use-user-media/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-user-media/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-user-media/src/useUserMedia.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-user-media`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](87-usefy-use-window-size.md)
