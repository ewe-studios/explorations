# @usefy/signature-pad

Electronic signature pad for React — hand-written ink engine with Bézier smoothing and velocity/pressure-based variable stroke width, undo/redo history, and a zero-dependency headless core

Source `usefy/packages/signature-pad/package.json:1`. This page covers `packages/signature-pad` at `aad13425f300`.

## Where the code lives

`packages/signature-pad/src/index.ts`, `packages/signature-pad/src/ink/index.ts`, `packages/signature-pad/tsup.config.ts`, `packages/signature-pad/vitest.setup.ts`, `packages/signature-pad/vitest.config.ts`, `packages/signature-pad/src/types.ts`.

Selected declarations and module names in source order include `SignaturePoint`, `SignaturePointerType`, `SignatureStroke`, `SignatureData`, `SignatureOptions`, `ResolvedSignatureOptions`, `PNGExportOptions`, `SVGExportOptions`, `DEFAULT_EXPORT_PADDING`, `DEFAULT_PEN_COLOR`, `DEFAULT_MIN_WIDTH`, `DEFAULT_MAX_WIDTH`, `DEFAULT_VELOCITY_FILTER_WEIGHT`, `DEFAULT_MIN_DISTANCE`, `DEFAULT_ACCEPT_POINTER_TYPES`, `toFinite`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/signature-pad"] --> N2["package.json"] --> N3["@usefy/signature-pad"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-isomorphic-layout-effect`, `@usefy/use-latest`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/web`.

Declared dependencies include `@usefy/use-isomorphic-layout-effect`, `@usefy/use-latest`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/signature-pad"] --> N2["@usefy/use-isomorphic-layout-effect"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [usefy / @usefy/use-isomorphic-layout-effect](44-usefy-use-isomorphic-layout-effect.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-latest](46-usefy-use-latest.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/web](04-usefy-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 38 tracked paths outside nested package directories. The index found declarations in 25. The following files have the most matches. Counts include fields and test helpers.

- `packages/signature-pad/src/types.ts` · 58 matches
- `packages/signature-pad/src/engine/createEngine.ts` · 42 matches
- `packages/signature-pad/src/ink/strokeWalker.ts` · 28 matches
- `packages/signature-pad/src/SignaturePad.tsx` · 27 matches

## Read the implementation

Source `usefy/packages/signature-pad/src/index.ts:15`

```ts
export * from "./headless";

export { SignaturePad } from "./SignaturePad";
export type {
```

Source `usefy/packages/signature-pad/src/ink/index.ts:5`

```ts
export {
  filterPoints,
  passesMinDistance,
  pointDistance,
```

Source `usefy/packages/signature-pad/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

/**
 * Minimal build — @usefy/signature-pad deliberately has NO CSS pipeline
```

## Verification

Start with `packages/signature-pad/src/SignaturePad.test.tsx`, `packages/signature-pad/src/engine/createEngine.test.ts`, `packages/signature-pad/src/engine/png.test.ts`, `packages/signature-pad/src/engine/render.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `size`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/signature-pad`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](15-usefy-spotlight-tour.md)
