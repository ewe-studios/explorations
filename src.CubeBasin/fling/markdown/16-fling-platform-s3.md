# @fling/platform-s3

S3-compatible object storage for every platform whose store speaks the S3 API (AWS S3, DigitalOcean Spaces, MinIO, any other): the S3Blobs adapter, binding uploads by SHA-256 or Content-MD5, and its client from the environment. Consumed as TypeScript source.

Source `fling/platforms/s3/package.json:1`. This page covers `platforms/s3` at `22f3b9d0bb80`.

## Where the code lives

`platforms/s3/vitest.config.ts`, `platforms/s3/src/env.ts`, `platforms/s3/src/blobs.ts`.

Selected declarations and module names in source order include `S3Env`, `S3Settings`, `s3Settings`, `s3FromEnv`, `S3_CLIENT_CONFIG`, `S3Digest`, `S3BlobsOptions`, `S3Blobs`.


```mermaid
flowchart TD
    N0["fling source tree"] --> N1["platforms/s3"] --> N2["package.json"] --> N3["@fling/platform-s3"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@fling/api`.

Other manifests here that declare this name include `@fling/platform-aws`, `@fling/platform-node`.

Declared dependencies include `@aws-sdk/client-s3`, `@aws-sdk/s3-request-presigner`, `@fling/api`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@fling/platform-aws"] --> N1["@fling/platform-s3"] --> N2["@aws-sdk/client-s3"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [fling / @fling/api](04-fling-api.md) · `dependencies` · `workspace:*`
- [fling / @fling/conformance](07-fling-conformance.md) · `devDependencies` · `workspace:*`

### Manifests that reference this package

- [fling / @fling/platform-aws](11-fling-platform-aws.md) · `dependencies` · `workspace:*`
- [fling / @fling/platform-node](15-fling-platform-node.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 8 tracked paths outside nested package directories. The index found declarations in 5. The following files have the most matches. Counts include fields and test helpers.

- `platforms/s3/src/blobs.ts` · 23 matches
- `platforms/s3/src/env.ts` · 14 matches
- `platforms/s3/tests/services.ts` · 6 matches
- `platforms/s3/tests/env.test.ts` · 3 matches

## Read the implementation

Source `fling/platforms/s3/vitest.config.ts:1`

```ts
import { defineConfig } from 'vitest/config'
import { sharedTest } from '../../vitest.shared.ts'

export default defineConfig({ test: sharedTest })
```

Source `fling/platforms/s3/src/env.ts:19`

```ts
import { S3Client } from '@aws-sdk/client-s3'
import type { Blobs } from '@fling/api/blobs'
import { S3_CLIENT_CONFIG, S3Blobs, type S3Digest } from './blobs.ts'
```

Source `fling/platforms/s3/src/blobs.ts:1`

```ts
import {
  CopyObjectCommand,
  DeleteObjectCommand,
  DeleteObjectsCommand,
```

## Verification

Start with `platforms/s3/tests/conformance.test.ts`, `platforms/s3/tests/env.test.ts`, `platforms/s3/tests/services.ts`.

Declared script names include `build`, `typecheck`, `test`.

**Change impact.** Check the contract in `@fling/platform-aws` when changing `@fling/platform-s3`. A package test can pass while its caller still expects the earlier interface.

## Continue

[fling](00-overview.md) · [Local index](README.md) · [Next chapter](17-llm-proxy.md)
