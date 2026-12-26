# @fling/shared

Shared contracts for Fling: zod schemas, slug/host rules, manifest hashing, site-cookie format. Consumed as TypeScript source.

Source `fling/packages/shared/package.json:1`. This page covers `packages/shared` at `22f3b9d0bb80`.

## Where the code lives

`packages/shared/src/index.ts`, `packages/shared/src/mcp/index.ts`, `packages/shared/vitest.config.ts`, `packages/shared/src/api.ts`, `packages/shared/src/kvs.ts`, `packages/shared/src/zip.ts`.

Selected declarations and module names in source order include `VisibilitySchema`, `Visibility`, `MeSchema`, `Me`, `SiteSchema`, `Site`, `SiteWithAudienceSchema`, `SiteWithAudience`, `VersionSchema`, `Version`, `SiteDetailSchema`, `SiteDetail`, `SiteListSchema`, `SiteList`, `SitePathSchema`, `SitePath`.


```mermaid
flowchart TD
    N0["fling source tree"] --> N1["packages/shared"] --> N2["package.json"] --> N3["@fling/shared"]
```

## Dependency boundary

Other manifests here that declare this name include `@fling/api`, `@fling/web`, `@fling/edge`, `@fling/conformance`, `@fling/e2e`, `@fling/platform-aws`, `@fling/platform-azure`, `@fling/platform-cloudflare`, `@fling/platform-gcp`, `@fling/platform-node`.

Declared dependencies include `@cfworker/json-schema`, `fflate`, `marked`, `safe-regex2`, `zod`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@fling/api"] --> N1["@fling/shared"] --> N2["@cfworker/json-schema"]
```

## Read the implementation

Source `fling/packages/shared/src/index.ts:3`

```ts
export * from './access.ts'
export * from './api.ts'
export * from './archive-policy.ts'
export * from './audience.ts'
```

Source `fling/packages/shared/src/mcp/index.ts:6`

```ts
export * from './errors.ts'
export * from './gates.ts'
export * from './handlers.ts'
export * from './operations.ts'
```

Source `fling/packages/shared/vitest.config.ts:1`

```ts
import { defineConfig } from 'vitest/config'
import { sharedTest } from '../../vitest.shared.ts'

export default defineConfig({ test: sharedTest })
```

## Verification

Start with `packages/shared/tests/access.test.ts`, `packages/shared/tests/audience.test.ts`, `packages/shared/tests/comments.test.ts`, `packages/shared/tests/forms.test.ts`.

Declared script names include `typecheck`, `test`, `build`.

**Change impact.** Check the contract in `@fling/api` when changing `@fling/shared`. A package test can pass while its caller still expects the earlier interface.

## Continue

[fling](00-overview.md) · [Local index](README.md) · [Next chapter](11-fling-platform-aws.md)
