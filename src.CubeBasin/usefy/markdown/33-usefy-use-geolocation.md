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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-geolocation/src/types.ts` · 38 matches
- `packages/hooks/use-geolocation/src/utils.ts` · 2 matches
- `packages/hooks/use-geolocation/src/useGeolocation.ts` · 1 matches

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
