# @fling/platform-node

Fling on Node: the Node host (one HTTP server that routes by host, as the Cloudflare Worker does), the Postgres Table, the Postgres live fan-out and the SMTP mailer. A platform of its own (src/main.ts) and a library the cloud platforms that run on Node import. Consumed as TypeScript source.

Source `fling/platforms/node/package.json:1`. This page covers `platforms/node` at `22f3b9d0bb80`.

## Where the code lives

`platforms/node/src/main.ts`, `platforms/node/vitest.config.ts`, `platforms/node/drizzle.config.ts`, `platforms/node/src/host.ts`, `platforms/node/src/blobs.ts`, `platforms/node/scripts/build.mjs`.

Selected declarations and module names in source order include `NODE_DRIVERS`, `TickAuthorizer`, `sharedSecretTicks`, `TICK_PATHS`, `PageFiles`, `NodeHostOptions`, `DEFAULT_TICK_BUDGET_MS`, `VIEW_FLUSH_EVERY_MS`, `DEFAULT_MAX_BODY_BYTES`, `NodeHost`, `createNodeHost`.


```mermaid
flowchart TD
    N0["fling source tree"] --> N1["platforms/node"] --> N2["package.json"] --> N3["@fling/platform-node"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@fling/api`, `@fling/platform-s3`, `@fling/shared`.

Other manifests here that declare this name include `@fling/platform-azure`, `@fling/platform-gcp`.

Declared dependencies include `@electric-sql/pglite`, `@fling/api`, `@fling/platform-s3`, `@fling/shared`, `@hono/node-server`, `drizzle-orm`, `nodemailer`, `pg`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@fling/platform-azure"] --> N1["@fling/platform-node"] --> N2["@electric-sql/pglite"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [fling / @fling/api](04-fling-api.md) · `dependencies` · `workspace:*`
- [fling / @fling/conformance](07-fling-conformance.md) · `devDependencies` · `workspace:*`
- [fling / @fling/platform-s3](16-fling-platform-s3.md) · `dependencies` · `workspace:*`
- [fling / @fling/shared](10-fling-shared.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [fling / @fling/platform-azure](12-fling-platform-azure.md) · `dependencies` · `workspace:*`
- [fling / @fling/platform-gcp](14-fling-platform-gcp.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 48 tracked paths outside nested package directories. The index found declarations in 18. The following files have the most matches. Counts include fields and test helpers.

- `platforms/node/src/table/postgres.ts` · 46 matches
- `platforms/node/src/host.ts` · 36 matches
- `platforms/node/src/main.ts` · 27 matches
- `platforms/node/src/mail/smtp.ts` · 24 matches

## Read the implementation

Source `fling/platforms/node/src/main.ts:30`

```ts
import { mkdirSync } from 'node:fs'
import { resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import { PGlite } from '@electric-sql/pglite'
```

Source `fling/platforms/node/src/main.ts:34`

```ts
import { type Config, loadBaseConfig, secretsFromEnv } from '@fling/api/config'
import { buildDeps } from '@fling/api/deps'
import { TableDocLog } from '@fling/api/doc-log/table'
import { MemoryLiveHub } from '@fling/api/live-memory'
```

Source `fling/platforms/node/src/main.ts:38`

```ts
import { MAINTAIN_EVERY_MS } from '@fling/api/maintenance'
import { TableRouteTable } from '@fling/api/route-table/table'
import { purgeExpiredExtra, runMigrationJob, runTick, type TickExtras } from '@fling/api/runtime'
import { MemoryServerLogs } from '@fling/api/servers/memory-logs'
```

## Verification

Start with `platforms/node/tests/blobs.test.ts`, `platforms/node/tests/host.test.ts`, `platforms/node/tests/postgres.test.ts`, `platforms/node/tests/services.ts`.

Declared script names include `build`, `typecheck`, `test`, `start`, `db:generate`.

**Change impact.** Check the contract in `@fling/platform-azure` when changing `@fling/platform-node`. A package test can pass while its caller still expects the earlier interface.

## Continue

[fling](00-overview.md) · [Local index](README.md) · [Next chapter](16-fling-platform-s3.md)
