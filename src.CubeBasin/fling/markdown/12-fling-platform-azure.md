# @fling/platform-azure

Fling on Azure: the Node host (platforms/node) on Container Apps with the Cosmos DB, Blob Storage, Web PubSub and Communication Services Email adapters. `build` bundles it into dist/main.mjs, the container image's entry point (Dockerfile).

Source `fling/platforms/azure/package.json:1`. This page covers `platforms/azure` at `22f3b9d0bb80`.

## Where the code lives

`platforms/azure/src/main.ts`, `platforms/azure/vitest.config.ts`, `platforms/azure/src/deps.ts`, `platforms/azure/src/host.ts`, `platforms/azure/src/live.ts`, `platforms/azure/src/settings.ts`.

Selected declarations and module names in source order include `AZURE_DRIVERS`, `AzureClients`, `AzureDeps`, `buildAzureDeps`, `AzureHostOptions`, `createAzureHost`, `LIVE_EVENTS_PATH`, `PubSubConnections`, `webPubSubConnections`, `groupOf`, `watchGroupOf`, `WebPubSubLiveHub`, `LiveEventsOptions`, `handleLiveEvents`.


```mermaid
flowchart TD
    N0["fling source tree"] --> N1["platforms/azure"] --> N2["package.json"] --> N3["@fling/platform-azure"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@fling/api`, `@fling/platform-node`, `@fling/shared`.

Declared dependencies include `@azure/communication-email`, `@azure/cosmos`, `@azure/identity`, `@azure/storage-blob`, `@azure/web-pubsub`, `@fling/api`, `@fling/platform-node`, `@fling/shared`, `@hono/node-server`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@fling/platform-azure"] --> N1["@azure/communication-email"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [fling / @fling/api](04-fling-api.md) · `dependencies` · `workspace:*`
- [fling / @fling/conformance](07-fling-conformance.md) · `devDependencies` · `workspace:*`
- [fling / @fling/platform-node](15-fling-platform-node.md) · `dependencies` · `workspace:*`
- [fling / @fling/shared](10-fling-shared.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 39 tracked paths outside nested package directories. The index found declarations in 16. The following files have the most matches. Counts include fields and test helpers.

- `platforms/azure/src/table/cosmos.ts` · 50 matches
- `platforms/azure/src/blobs/blob.ts` · 26 matches
- `platforms/azure/src/live.ts` · 21 matches
- `platforms/azure/src/mail/acs.ts` · 18 matches

## Read the implementation

Source `fling/platforms/azure/src/main.ts:27`

```ts
import { fileURLToPath } from 'node:url'
import { EmailClient } from '@azure/communication-email'
import { CosmosClient } from '@azure/cosmos'
import { DefaultAzureCredential } from '@azure/identity'
```

Source `fling/platforms/azure/vitest.config.ts:1`

```ts
import { defineConfig } from 'vitest/config'
import { sharedTest } from '../../vitest.shared.ts'

export default defineConfig({ test: sharedTest })
```

Source `fling/platforms/azure/src/deps.ts:8`

```ts
import type { Container } from '@azure/cosmos'
import type { BlobServiceClient } from '@azure/storage-blob'
import { HostUploads } from '@fling/api/blobs/host-uploads'
import type { Config } from '@fling/api/config'
```

## Verification

Start with `platforms/azure/infra/tests/module.tftest.hcl`, `platforms/azure/tests/blobs.test.ts`, `platforms/azure/tests/conformance.test.ts`, `platforms/azure/tests/host.test.ts`.

Declared script names include `build`, `typecheck`, `test`.

**Integration check.** Resolve `@azure/communication-email` in the environment that builds `@fling/platform-azure`. Record the version before comparing results across deployments.

## Continue

[fling](00-overview.md) · [Local index](README.md) · [Next chapter](13-fling-platform-cloudflare.md)
