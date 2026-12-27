# rocketflare

Rocketflare — the kit for agentic business applications: one multi-tenant app holding every process as a domain — pnpm workspace: apps/web (Hono API + React UI on Cloudflare Workers), apps/cli, packages/shared

Source `rocketflare/package.json:1`. This page covers `.` at `9d7205085f79`.

## Where the code lives

`scripts/placement-probe/worker.js`, `.claude/skills/rf-security/tools/lib.mjs`, `scripts/release.mjs`, `scripts/replant.mjs`, `scripts/upgrade.mjs`, `scripts/ci-local.mjs`.

Selected declarations and module names in source order include `ProbeObject`, `ProbeWorkflow`, `TOOLS`, `SKILL`, `UPSTREAM`, `REPO`, `runsRoot`, `markerPath`, `readJson`, `exists`, `readUpstream`, `writeNew`, `writeJsonNew`, `writeFile`, `writeJson`, `keepBefore`.


```mermaid
flowchart TD
    N0["rocketflare source tree"] --> N1["Root"] --> N2["package.json"] --> N3["rocketflare"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["rocketflare"] --> N1["Selected code"] --> N2["worker.js"]
```

## Source coverage

This directory contains 490 tracked paths outside nested package directories. The index found declarations in 202. The following files have the most matches. Counts include fields and test helpers.

- `scripts/lib/kit-boundaries.d.mts` · 158 matches
- `scripts/replant/inventory.d.mts` · 128 matches
- `.claude/skills/rf-security/tools/audit.mjs` · 96 matches
- `scripts/lib/kit-boundaries.mjs` · 69 matches

## Read the implementation

Source `rocketflare/scripts/placement-probe/worker.js:8`

```js
import { DurableObject, WorkflowEntrypoint } from 'cloudflare:workers'

const SAMPLES = 5
```

Source `rocketflare/.claude/skills/rf-security/tools/lib.mjs:2`

```mjs
import { spawnSync } from 'node:child_process'
import fs from 'node:fs'
import os from 'node:os'
import path from 'node:path'
```

Source `rocketflare/scripts/placement-probe/worker.js:56`

```js
export class ProbeObject extends DurableObject {
  measure(caller) {
    return measure(this.env, `eu object from ${caller}`)
  }
```

## Verification

Declared script names include `dev`, `dev:stop`, `dev:status`, `dev:tunnel`, `dev:db:up`, `dev:db:down`, `dev:db:status`, `bootstrap`, `design:docs`, `design:lint`, `examples`, `map`.

**Scope check.** Use `package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[rocketflare](00-overview.md) · [Local index](README.md) · [Next chapter](03-rocketflare-cli.md)
