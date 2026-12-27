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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [fling / @fling/api](04-fling-api.md) · `dependencies` · `workspace:*`
- [fling / @fling/conformance](07-fling-conformance.md) · `dependencies` · `workspace:*`
- [fling / @fling/e2e](09-fling-e2e.md) · `dependencies` · `workspace:*`
- [fling / @fling/edge](03-fling-edge.md) · `dependencies` · `workspace:*`
- [fling / @fling/platform-aws](11-fling-platform-aws.md) · `dependencies` · `workspace:*`
- [fling / @fling/platform-azure](12-fling-platform-azure.md) · `dependencies` · `workspace:*`
- [fling / @fling/platform-cloudflare](13-fling-platform-cloudflare.md) · `dependencies` · `workspace:*`
- [fling / @fling/platform-gcp](14-fling-platform-gcp.md) · `dependencies` · `workspace:*`
- [fling / @fling/platform-node](15-fling-platform-node.md) · `dependencies` · `workspace:*`
- [fling / @fling/web](06-fling-web.md) · `dependencies` · `workspace:*`
- [fling / @nearform/fling](05-nearform-fling.md) · `devDependencies` · `workspace:*`

## Source coverage

This directory contains 85 tracked paths outside nested package directories. The index found declarations in 75. The following files have the most matches. Counts include fields and test helpers.

- `packages/shared/src/api.ts` · 113 matches
- `packages/shared/src/mcp-tools.ts` · 103 matches
- `packages/shared/src/forms.ts` · 99 matches
- `packages/shared/src/site-routing.ts` · 94 matches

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
