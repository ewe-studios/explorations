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
