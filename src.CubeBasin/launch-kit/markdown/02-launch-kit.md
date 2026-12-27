# launch-kit

Launch Kit: the smallest app that passes the Launch kit contract (Hono on Cloudflare Workers, Neon Postgres, OIDC sign-in).

Source `launch-kit/package.json:1`. This page covers `.` at `36524010d225`.

## Where the code lives

`scripts/dev.mjs`, `scripts/gate.mjs`, `scripts/init.mjs`, `scripts/test.mjs`, `scripts/bundle.mjs`, `scripts/upgrade.mjs`.

Selected declarations and module names in source order include `USAGE`, `UsageError`, `parseArgs`, `appReadme`, `init`, `GATE_BRANCH_RE`, `neonEndpoint`, `testTarget`, `BundleError`, `upgrade`.


```mermaid
flowchart TD
    N0["launch-kit source tree"] --> N1["Root"] --> N2["package.json"] --> N3["launch-kit"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["launch-kit"] --> N1["Selected code"] --> N2["dev.mjs"]
```

## Source coverage

This directory contains 60 tracked paths outside nested package directories. The index found declarations in 28. The following files have the most matches. Counts include fields and test helpers.

- `scripts/lib/bundle-lib.mjs` · 31 matches
- `scripts/bundle.mjs` · 30 matches
- `scripts/deployer.mjs` · 25 matches
- `scripts/kit-check.mjs` · 18 matches

## Read the implementation

Source `launch-kit/scripts/dev.mjs:16`

```mjs
import { spawn } from 'node:child_process'
import { mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import path from 'node:path'
import { devPorts, WEB_DIR } from './lib/dev-vars.mjs'
```

Source `launch-kit/scripts/gate.mjs:6`

```mjs
import { spawnSync } from 'node:child_process'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { GATE_STEPS, GATE_USAGE, gateList, parseGateArgs } from './lib/gate-lib.mjs'
```

Source `launch-kit/scripts/init.mjs:26`

```mjs
import { spawnSync } from 'node:child_process'
import { existsSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
```

## Verification

Start with `docker-compose.test.yml`, `scripts/tests/bootstrap.test.mjs`, `scripts/tests/bundle-lib.test.mjs`, `scripts/tests/deployer.test.mjs`.

Declared script names include `init`, `bootstrap`, `dev`, `dev:stop`, `dev:db:up`, `gate`, `lint`, `lint:fix`, `typecheck`, `test`, `build`, `db:generate`.

**Scope check.** Use `package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[launch-kit](00-overview.md) · [Local index](README.md) · [Next chapter](03-launch-kit-web.md)
