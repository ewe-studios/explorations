# @usefy/spotlight-tour

React onboarding tour with a tracking spotlight overlay, animated step transitions, headless hook, and enterprise a11y

Source `usefy/packages/spotlight-tour/package.json:1`. This page covers `packages/spotlight-tour` at `aad13425f300`.

## Where the code lives

`packages/spotlight-tour/src/index.ts`, `packages/spotlight-tour/src/engine/index.ts`, `packages/spotlight-tour/tsup.config.ts`, `packages/spotlight-tour/vitest.setup.ts`, `packages/spotlight-tour/vitest.config.ts`, `packages/spotlight-tour/src/types.ts`.

Selected declarations and module names in source order include `Rect`, `TourTarget`, `TourPlacement`, `MissingTargetPolicy`, `TourStep`, `UseSpotlightTourOptions`, `SpotlightGeometry`, `TourController`, `TourLabels`, `SpotlightTourClassNames`, `RenderStepContext`, `UseSpotlightTourReturn`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/spotlight-tour"] --> N2["package.json"] --> N3["@usefy/spotlight-tour"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-controllable-state`, `@usefy/use-focus-trap`, `@usefy/use-hotkeys`, `@usefy/use-isomorphic-layout-effect`, `@usefy/use-latest`, `@usefy/use-mutation-observer`, `@usefy/use-reduced-motion`, `@usefy/use-resize-observer`, `@usefy/use-scroll-lock`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/web`.

Declared dependencies include `@usefy/use-controllable-state`, `@usefy/use-focus-trap`, `@usefy/use-hotkeys`, `@usefy/use-isomorphic-layout-effect`, `@usefy/use-latest`, `@usefy/use-mutation-observer`, `@usefy/use-reduced-motion`, `@usefy/use-resize-observer`, `@usefy/use-scroll-lock`, `clsx`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/spotlight-tour"] --> N2["@usefy/use-controllable-state"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [usefy / @usefy/use-controllable-state](20-usefy-use-controllable-state.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-focus-trap](31-usefy-use-focus-trap.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-hotkeys](35-usefy-use-hotkeys.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-isomorphic-layout-effect](44-usefy-use-isomorphic-layout-effect.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-latest](46-usefy-use-latest.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-mutation-observer](56-usefy-use-mutation-observer.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-reduced-motion](68-usefy-use-reduced-motion.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-resize-observer](69-usefy-use-resize-observer.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-scroll-lock](71-usefy-use-scroll-lock.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/web](04-usefy-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 46 tracked paths outside nested package directories. The index found declarations in 26. The following files have the most matches. Counts include fields and test helpers.

- `packages/spotlight-tour/src/types.ts` · 80 matches
- `packages/spotlight-tour/src/components/Tooltip/Tooltip.tsx` · 21 matches
- `packages/spotlight-tour/src/SpotlightTour.tsx` · 21 matches
- `packages/spotlight-tour/src/engine/computeTooltipPosition.ts` · 18 matches

## Read the implementation

Source `usefy/packages/spotlight-tour/src/index.ts:5`

```ts
export { SpotlightTour, type SpotlightTourProps } from "./SpotlightTour";
export {
  SpotlightBeacon,
  type SpotlightBeaconProps,
```

Source `usefy/packages/spotlight-tour/src/engine/index.ts:1`

```ts
export { getSpotlightRect } from "./getSpotlightRect";
export {
  computeTooltipPosition,
  type ComputeTooltipPositionInput,
```

Source `usefy/packages/spotlight-tour/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";
import postcss from "postcss";
import autoprefixer from "autoprefixer";
import * as sass from "sass";
```

## Verification

Start with `packages/spotlight-tour/src/SpotlightTour.test.tsx`, `packages/spotlight-tour/src/components/Beacon/Beacon.test.tsx`, `packages/spotlight-tour/src/components/Tooltip/Tooltip.test.tsx`, `packages/spotlight-tour/src/engine/computeTooltipPosition.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/spotlight-tour`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](16-usefy-virtual-keyboard.md)
