# @usefy/use-geolocation

A React hook for accessing geolocation with real-time tracking and distance calculation

Source `usefy/packages/hooks/use-geolocation/package.json:1`. This page covers `packages/hooks/use-geolocation` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-geolocation/src/index.ts`, `packages/hooks/use-geolocation/tsup.config.ts`, `packages/hooks/use-geolocation/vitest.setup.ts`, `packages/hooks/use-geolocation/vitest.config.ts`, `packages/hooks/use-geolocation/src/types.ts`, `packages/hooks/use-geolocation/src/utils.ts`.

Selected declarations and module names in source order include `GeoCoordinates`, `GeoPosition`, `GeolocationErrorCode`, `GeolocationError`, `PermissionState`, `UseGeolocationOptions`, `UseGeolocationReturn`, `haversineDistance`, `calculateBearing`, `useGeolocation`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-geolocation"] --> N2["package.json"] --> N3["@usefy/use-geolocation"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-geolocation"]
```

## Read the implementation

Source `usefy/packages/hooks/use-geolocation/src/index.ts:1`

```ts
export { useGeolocation } from "./useGeolocation";
export type {
  GeoCoordinates,
  GeoPosition,
```

Source `usefy/packages/hooks/use-geolocation/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-geolocation/vitest.config.ts:1`

```ts
import { defineConfig } from "vitest/config";
import react from "@vitejs/plugin-react";

export default defineConfig({
```

## Verification

Start with `packages/hooks/use-geolocation/src/useGeolocation.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-geolocation`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](34-usefy-use-history-state.md)
