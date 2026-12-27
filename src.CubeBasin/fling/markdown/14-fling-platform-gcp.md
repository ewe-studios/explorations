# @fling/platform-gcp

Fling on Google Cloud: the Node host (platforms/node) on Cloud Run with the Firestore Table, the Cloud Storage Blobs and Cloud Scheduler's OIDC tick check. `build` bundles it with the web build into dist/, which the Dockerfile ships.

Source `fling/platforms/gcp/package.json:1`. This page covers `platforms/gcp` at `22f3b9d0bb80`.

## Where the code lives

`platforms/gcp/src/main.ts`, `platforms/gcp/vitest.config.ts`, `platforms/gcp/src/env.ts`, `platforms/gcp/src/host.ts`, `platforms/gcp/src/ticks.ts`, `platforms/gcp/scripts/build.mjs`.

Selected declarations and module names in source order include `Env`, `GCP_DRIVERS`, `UNSET_SECRET`, `gcpEnv`, `gcpConfig`, `tickServiceAccounts`, `GcpHostOptions`, `GcpHost`, `createGcpHost`, `GoogleIdTokenTicksOptions`, `googleIdTokenTicks`.


```mermaid
flowchart TD
    N0["fling source tree"] --> N1["platforms/gcp"] --> N2["package.json"] --> N3["@fling/platform-gcp"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@fling/api`, `@fling/platform-node`, `@fling/shared`.

Declared dependencies include `@fling/api`, `@fling/platform-node`, `@fling/shared`, `@google-cloud/firestore`, `@google-cloud/storage`, `google-auth-library`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@fling/platform-gcp"] --> N1["@fling/api"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [fling / @fling/api](04-fling-api.md) · `dependencies` · `workspace:*`
- [fling / @fling/conformance](07-fling-conformance.md) · `devDependencies` · `workspace:*`
- [fling / @fling/platform-node](15-fling-platform-node.md) · `dependencies` · `workspace:*`
- [fling / @fling/shared](10-fling-shared.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 34 tracked paths outside nested package directories. The index found declarations in 12. The following files have the most matches. Counts include fields and test helpers.

- `platforms/gcp/src/table/firestore.ts` · 33 matches
- `platforms/gcp/src/blobs/gcs.ts` · 21 matches
- `platforms/gcp/src/host.ts` · 14 matches
- `platforms/gcp/src/main.ts` · 11 matches

## Read the implementation

Source `fling/platforms/gcp/src/main.ts:17`

```ts
import { resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import { instanceFileEnv } from '@fling/api/runtime/node'
import { Firestore } from '@google-cloud/firestore'
```

Source `fling/platforms/gcp/vitest.config.ts:1`

```ts
import { defineConfig } from 'vitest/config'
import { sharedTest } from '../../vitest.shared.ts'

export default defineConfig({ test: sharedTest })
```

Source `fling/platforms/gcp/src/env.ts:13`

```ts
import { type Config, loadBaseConfig, secretsFromEnv } from '@fling/api/config'

export type Env = Record<string, string | undefined>
```

## Verification

Start with `platforms/gcp/infra/tests/module.tftest.hcl`, `platforms/gcp/tests/conformance.test.ts`, `platforms/gcp/tests/host.test.ts`, `platforms/gcp/tests/services.ts`.

Declared script names include `build`, `typecheck`, `test`.

**Integration check.** Resolve `@fling/api` in the environment that builds `@fling/platform-gcp`. Record the version before comparing results across deployments.

## Continue

[fling](00-overview.md) · [Local index](README.md) · [Next chapter](15-fling-platform-node.md)
