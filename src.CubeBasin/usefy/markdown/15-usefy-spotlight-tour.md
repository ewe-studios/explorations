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
