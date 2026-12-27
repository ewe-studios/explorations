# @fling/edge

Builds site routing and status code for the edge runtime.

Source `fling/edge/package.json:1`. This page covers `edge` at `22f3b9d0bb80`.

## Where the code lives

`edge/index.mjs`, `edge/build.mjs`, `edge/vitest.config.ts`, `edge/src/cloudfront.js`, `edge/src/server-status.js`.

Selected declarations and module names in source order include `SITE_ROUTER_SOURCE`, `SERVER_STATUS_SOURCE`, `renderSiteRouter`, `createSiteRouter`, `createServerStatus`, `toViewerResponseEvent`, `toCloudFrontEvent`, `isResponse`, `isInvoke`, `SITE_ROUTER_DIST`, `SITE_ROUTER_READABLE_DIST`, `SERVER_STATUS_DIST`, `SERVER_STATUS_READABLE_DIST`, `SITE_ROUTER_MAX_BYTES`, `EDGE_FUNCTION_MAX_BYTES`, `buildReadableSiteRouter`.


```mermaid
flowchart TD
    N0["fling source tree"] --> N1["edge"] --> N2["package.json"] --> N3["@fling/edge"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@fling/shared`.

Declared dependencies include `@fling/shared`, `esbuild`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@fling/edge"] --> N1["@fling/shared"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [fling / @fling/shared](10-fling-shared.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [fling / @fling/api](04-fling-api.md) · `devDependencies` · `workspace:*`

## Source coverage

This directory contains 14 tracked paths outside nested package directories. The index found declarations in 9. The following files have the most matches. Counts include fields and test helpers.

- `edge/index.d.mts` · 35 matches
- `edge/build.mjs` · 20 matches
- `edge/tests/site-router.test.ts` · 16 matches
- `edge/tests/legacy-parity.test.ts` · 16 matches

## Read the implementation

Source `fling/edge/index.mjs:6`

```mjs
import nodeCrypto from 'node:crypto'
import { buildServerStatus, buildSiteRouter } from './build.mjs'

export const SITE_ROUTER_SOURCE = buildSiteRouter()
```

Source `fling/edge/build.mjs:22`

```mjs
import { mkdirSync, writeFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'
import { buildSync, transformSync } from 'esbuild'
```

Source `fling/edge/index.mjs:11`

```mjs
export const SERVER_STATUS_SOURCE = buildServerStatus()

/** Substitute deploy-time placeholders. Use this when publishing the CloudFront Function too. */
export function renderSiteRouter({ appOrigin, siteScheme = 'https' }, source = SITE_ROUTER_SOURCE) {
```

## Verification

Start with `edge/tests/fixtures/site-router.legacy.js`, `edge/tests/legacy-parity.test.ts`, `edge/tests/server-status.test.ts`, `edge/tests/site-router.test.ts`.

Declared script names include `typecheck`, `test`, `build`.

**Integration check.** Resolve `@fling/shared` in the environment that builds `@fling/edge`. Record the version before comparing results across deployments.

## Continue

[fling](00-overview.md) · [Local index](README.md) · [Next chapter](04-fling-api.md)
