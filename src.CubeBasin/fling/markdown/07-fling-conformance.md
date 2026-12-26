# @fling/conformance

Checks that storage adapters satisfy the same behavior across platforms.

Source `fling/packages/conformance/package.json:1`. This page covers `packages/conformance` at `22f3b9d0bb80`.

## Where the code lives

`packages/conformance/src/index.ts`, `packages/conformance/vitest.config.ts`, `packages/conformance/src/blobs.ts`, `packages/conformance/src/store.ts`, `packages/conformance/src/table.ts`, `packages/conformance/src/mailer.ts`.

Selected declarations and module names in source order include `BlobsHarness`, `blobsConformance`, `storeConformance`, `tableConformance`, `DeliveredMail`, `MailerHarness`, `PROVIDER_FAILURES`, `ProviderFailure`, `EXPECTED_FAILURE`, `MailerConformanceOptions`, `message`, `mailerConformance`.


```mermaid
flowchart TD
    N0["fling source tree"] --> N1["packages/conformance"] --> N2["package.json"] --> N3["@fling/conformance"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@fling/api`, `@fling/shared`.

Declared dependencies include `@fling/api`, `@fling/shared`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@fling/conformance"] --> N1["@fling/api"]
```

## Read the implementation

Source `fling/packages/conformance/src/index.ts:6`

```ts
export { type BlobsHarness, blobsConformance } from './blobs.ts'
export { docLogConformance } from './doc-log.ts'
export {
  type Heard,
```

Source `fling/packages/conformance/vitest.config.ts:1`

```ts
import { defineConfig } from 'vitest/config'
import { sharedTest } from '../../vitest.shared.ts'

export default defineConfig({ test: sharedTest })
```

Source `fling/packages/conformance/src/blobs.ts:5`

```ts
import { createHash, randomUUID } from 'node:crypto'
import type { Blobs } from '@fling/api/blobs'
import { describe, expect, it } from 'vitest'
```

## Verification

Start with `packages/conformance/tests/core.test.ts`, `packages/conformance/tests/site-servers.test.ts`.

Declared script names include `typecheck`, `test`, `build`.

**Integration check.** Resolve `@fling/api` in the environment that builds `@fling/conformance`. Record the version before comparing results across deployments.

## Continue

[fling](00-overview.md) · [Local index](README.md) · [Next chapter](08-fling-doc.md)
