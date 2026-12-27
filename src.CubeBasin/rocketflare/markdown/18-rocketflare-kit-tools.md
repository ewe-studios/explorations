# @rocketflare/kit-tools

Supplies command-line build checks and bundle validation.

Source `rocketflare/packages/kit-tools/package.json:1`. This page covers `packages/kit-tools` at `9d7205085f79`.

## Where the code lives

`packages/kit-tools/bin/map.mjs`, `packages/kit-tools/bin/cfld.mjs`, `packages/kit-tools/bin/gate.mjs`, `packages/kit-tools/bin/test.mjs`, `packages/kit-tools/bin/guard.mjs`, `packages/kit-tools/bin/bundle.mjs`.

Selected declarations and module names in source order include `BundleError`, `USAGE`, `parseArgs`, `Stop`, `isBareId`, `PROTOCOL`, `SOURCES`, `DeployerError`, `readToml`, `buildPayload`.


```mermaid
flowchart TD
    N0["rocketflare source tree"] --> N1["packages/kit-tools"] --> N2["package.json"] --> N3["@rocketflare/kit-tools"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`, `@rocketflare/kit-sdk`.

Other manifests here that declare this name include `@rocketflare/evals`, `@rocketflare/kit-testkit`.

Declared dependencies include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`, `@rocketflare/kit-sdk`, `oxc-parser`, `postgres`, `typescript6`, `vite`, `wrangler`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/evals"] --> N1["@rocketflare/kit-tools"] --> N2["@rocketflare/kit-agents"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-agents](../../echo/markdown/06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-ai](../../echo/markdown/07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-contracts](../../echo/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](../../echo/markdown/10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-mcp](../../echo/markdown/14-rocketflare-kit-mcp.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-platform-cloudflare](../../echo/markdown/15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](../../echo/markdown/16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](../../echo/markdown/17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-ui](../../echo/markdown/19-rocketflare-kit-ui.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/shared](../../echo/markdown/22-rocketflare-shared.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-mcp](14-rocketflare-kit-mcp.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-platform-cloudflare](15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ui](19-rocketflare-kit-ui.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/shared](21-rocketflare-shared.md) · `devDependencies` · `workspace:*`

### Manifests that reference this package

- [echo / @echo/cli](../../echo/markdown/03-echo-cli.md) · `devDependencies` · `workspace:*`
- [echo / @echo/evals](../../echo/markdown/04-echo-evals.md) · `dependencies` · `workspace:*`
- [echo / @echo/web](../../echo/markdown/05-echo-web.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-ai](../../echo/markdown/07-rocketflare-kit-ai.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](../../echo/markdown/10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-platform-cloudflare](../../echo/markdown/15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](../../echo/markdown/17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/cli](03-rocketflare-cli.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/evals](04-rocketflare-evals.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](07-rocketflare-kit-ai.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-platform-cloudflare](15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/web](05-rocketflare-web.md) · `devDependencies` · `workspace:*`

## Source coverage

This directory contains 464 tracked paths outside nested package directories. The index found declarations in 383. The following files have the most matches. Counts include fields and test helpers.

- `packages/kit-tools/src/plugins/internal/plugin-lib.d.mts` · 259 matches
- `packages/kit-tools/src/plugins/internal/plugin-lib.mjs` · 204 matches
- `packages/kit-tools/src/upgrade/internal/upgrade-lib.d.mts` · 147 matches
- `packages/kit-tools/src/upgrade/upgrade-plan.d.mts` · 109 matches

## Read the implementation

Source `rocketflare/packages/kit-tools/bin/map.mjs:8`

```mjs
import { readFileSync } from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import {
```

Source `rocketflare/packages/kit-tools/bin/cfld.mjs:4`

```mjs
import { spawn } from 'node:child_process'
import { readFileSync } from 'node:fs'
import { createRequire } from 'node:module'
import path from 'node:path'
```

Source `rocketflare/packages/kit-tools/bin/gate.mjs:16`

```mjs
import { spawnSync } from 'node:child_process'
import { readFileSync } from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
```

## Verification

Start with `packages/kit-tools/tests/api/db-roles-concurrency.test.ts`, `packages/kit-tools/tests/api/db-roles-legacy.test.ts`, `packages/kit-tools/tests/api/db-roles.test.ts`, `packages/kit-tools/tests/api/examples-flags.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@rocketflare/evals` when changing `@rocketflare/kit-tools`. A package test can pass while its caller still expects the earlier interface.

## Continue

[rocketflare](00-overview.md) · [Local index](README.md) · [Next chapter](19-rocketflare-kit-ui.md)
