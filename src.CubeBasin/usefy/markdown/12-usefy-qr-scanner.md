# @usefy/qr-scanner

QR code scanner for React — the platform's native BarcodeDetector where it exists, a hand-written ISO/IEC 18004 decoder where it doesn't: camera and still image, Reed–Solomon error correction, perspective correction, ECI, and a zero-dependency headless core

Source `usefy/packages/qr-scanner/package.json:1`. This page covers `packages/qr-scanner` at `aad13425f300`.

## Where the code lives

`packages/qr-scanner/src/index.ts`, `packages/qr-scanner/src/worker.ts`, `packages/qr-scanner/src/decode/index.ts`, `packages/qr-scanner/tsup.config.ts`, `packages/qr-scanner/vitest.setup.ts`, `packages/qr-scanner/vitest.config.ts`.

Selected declarations and module names in source order include `Point`, `Quad`, `ImageSource`, `GrayImage`, `ModuleGrid`, `BinarizerMode`, `Binarizer`, `QRScanEngine`, `QRSegmentMode`, `QRScanSegment`, `StructuredAppendInfo`, `QRSymbolInfo`, `QRScanResult`, `EnginePreference`, `InvertMode`, `SamplingMode`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/qr-scanner"] --> N2["package.json"] --> N3["@usefy/qr-scanner"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/qr-code`, `@usefy/use-controllable-state`, `@usefy/use-event-callback`, `@usefy/use-event-listener`, `@usefy/use-isomorphic-layout-effect`, `@usefy/use-page-visibility`, `@usefy/use-reduced-motion`, `@usefy/use-user-media`.

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/web`.

Declared dependencies include `@usefy/qr-code`, `@usefy/use-controllable-state`, `@usefy/use-event-callback`, `@usefy/use-event-listener`, `@usefy/use-isomorphic-layout-effect`, `@usefy/use-page-visibility`, `@usefy/use-reduced-motion`, `@usefy/use-user-media`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/qr-scanner"] --> N2["@usefy/qr-code"]
```

## Read the implementation

Source `usefy/packages/qr-scanner/src/index.ts:9`

```ts
export { QRScanner, type QRScannerProps, type QRScannerController } from "./QRScanner";
export {
  useQRScanner,
  type Decoder,
```

Source `usefy/packages/qr-scanner/src/worker.ts:1`

```ts
import { QRDecodeError } from "./errors";
import { decodeImageData } from "./decodeImage";
import type { WorkerDecodeRequest, WorkerResponse } from "./worker-protocol";
```

Source `usefy/packages/qr-scanner/src/decode/index.ts:1`

```ts
export { BitReader } from "./bitreader";
export { decodeSegmentText, decodeWithLabel, eciLabel, isValidUtf8 } from "./charset";
export {
  deinterleave,
```

## Verification

Start with `packages/qr-scanner/src/QRScanner.test.tsx`, `packages/qr-scanner/src/decode/bitreader.test.ts`, `packages/qr-scanner/src/decode/charset.test.ts`, `packages/qr-scanner/src/decode/codewords.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `size`, `bench`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/qr-scanner`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](13-usefy-scroll-progress.md)
