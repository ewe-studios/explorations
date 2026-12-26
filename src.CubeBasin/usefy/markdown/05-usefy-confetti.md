# @usefy/confetti

Canvas confetti and celebration engine for React — pooled particle physics, burst and continuous emit modes, and a zero-dependency headless core

Source `usefy/packages/confetti/package.json:1`. This page covers `packages/confetti` at `aad13425f300`.

## Where the code lives

`packages/confetti/src/index.ts`, `packages/confetti/tsup.config.ts`, `packages/confetti/vitest.setup.ts`, `packages/confetti/vitest.config.ts`, `packages/confetti/src/types.ts`, `packages/confetti/src/presets.ts`.

Selected declarations and module names in source order include `BuiltinShape`, `SpriteEntry`, `SpriteShape`, `PathShape`, `CustomShape`, `ConfettiShape`, `FireOptions`, `ResolvedFireOptions`, `EmitOptions`, `ConfettiEngineOptions`, `EmitHandle`, `ConfettiEngine`, `Particle`, `DEFAULT_COLORS`, `DEFAULT_SHAPES`, `DEFAULT_PARTICLES_PER_SECOND`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/confetti"] --> N2["package.json"] --> N3["@usefy/confetti"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-isomorphic-layout-effect`, `@usefy/use-latest`, `@usefy/use-page-visibility`, `@usefy/use-reduced-motion`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/web`.

Declared dependencies include `@usefy/use-isomorphic-layout-effect`, `@usefy/use-latest`, `@usefy/use-page-visibility`, `@usefy/use-reduced-motion`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/confetti"] --> N2["@usefy/use-isomorphic-layout-effect"]
```

## Read the implementation

Source `usefy/packages/confetti/src/index.ts:17`

```ts
export * from "./headless";

export { Confetti } from "./Confetti";
export type { ConfettiController, ConfettiProps } from "./Confetti";
```

Source `usefy/packages/confetti/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

/**
 * Minimal build — @usefy/confetti deliberately has NO CSS pipeline
```

Source `usefy/packages/confetti/vitest.setup.ts:1`

```ts
import { afterEach, vi } from "vitest";

// The engine tests install their own rAF / matchMedia / ResizeObserver
// doubles per test file, so this setup stays minimal. It only guarantees
```

## Verification

Start with `packages/confetti/src/Confetti.test.tsx`, `packages/confetti/src/engine/createEngine.test.ts`, `packages/confetti/src/engine/draw.test.ts`, `packages/confetti/src/engine/physics.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `size`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/confetti`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](06-usefy-diff-viewer.md)
