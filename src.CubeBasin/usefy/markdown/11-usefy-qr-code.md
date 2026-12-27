# @usefy/qr-code

QR code generator for React — hand-written ISO/IEC 18004 encoder with Reed–Solomon error correction, SVG/canvas/PNG output, module & eye shapes, gradients, logo embedding with scannability validation, and a zero-dependency RSC-safe headless core

Source `usefy/packages/qr-code/package.json:1`. This page covers `packages/qr-code` at `aad13425f300`.

## Where the code lives

`packages/qr-code/src/index.ts`, `packages/qr-code/src/encode/index.ts`, `packages/qr-code/src/render/index.ts`, `packages/qr-code/tsup.config.ts`, `packages/qr-code/vitest.setup.ts`, `packages/qr-code/vitest.config.ts`.

Selected declarations and module names in source order include `encodeCached`, `cacheSize`, `clearCache`, `ErrorCorrectionLevel`, `QRSegmentMode`, `QRSegment`, `QRMatrix`, `EncodeOptions`, `QRGradientStop`, `QRGradient`, `QRModuleShape`, `QREyeShape`, `QRLogoOptions`, `QRStyleOptions`, `QROptions`, `LogoSafety`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/qr-code"] --> N2["package.json"] --> N3["@usefy/qr-code"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-isomorphic-layout-effect`, `@usefy/use-latest`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/web`, `@usefy/qr-scanner`.

Declared dependencies include `@usefy/use-isomorphic-layout-effect`, `@usefy/use-latest`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/qr-code"] --> N2["@usefy/use-isomorphic-layout-effect"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [usefy / @usefy/use-isomorphic-layout-effect](44-usefy-use-isomorphic-layout-effect.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-latest](46-usefy-use-latest.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [usefy / @usefy/qr-scanner](12-usefy-qr-scanner.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/web](04-usefy-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 70 tracked paths outside nested package directories. The index found declarations in 47. The following files have the most matches. Counts include fields and test helpers.

- `packages/qr-code/src/types.ts` · 71 matches
- `packages/qr-code/src/render/style.ts` · 31 matches
- `packages/qr-code/src/render/geometry.ts` · 23 matches
- `packages/qr-code/src/QRCode.tsx` · 20 matches

## Read the implementation

Source `usefy/packages/qr-code/src/index.ts:10`

```ts
export { QRCode } from "./QRCode";
export type { QRCodeController, QRCodeProps } from "./QRCode";
export { useQRCode } from "./useQRCode";
export type { UseQRCodeOptions, UseQRCodeReturn } from "./useQRCode";
```

Source `usefy/packages/qr-code/src/encode/index.ts:1`

```ts
export { encodeQR } from "./encodeQR";
export {
  EC_FORMAT_BITS,
  EC_LEVELS,
```

Source `usefy/packages/qr-code/src/render/index.ts:1`

```ts
export {
  DEFAULT_BG,
  DEFAULT_FG,
  contrastRatio,
```

## Verification

Start with `packages/qr-code/src/QRCode.test.tsx`, `packages/qr-code/src/cache.test.ts`, `packages/qr-code/src/encode/bitstream.test.ts`, `packages/qr-code/src/encode/capacity.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `size`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/qr-code`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](12-usefy-qr-scanner.md)
