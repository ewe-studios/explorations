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
