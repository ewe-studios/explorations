# echo

Echo — pnpm workspace: apps/web (Hono API + React UI on Cloudflare Workers), apps/cli, packages/shared

Source `echo/package.json:1`. This page covers `.` at `68a5dd9c3f3d`.

## Where the code lives

`.claude/skills/rf-security/tools/lib.mjs`, `.claude/skills/rf-agent-docs/check.mjs`, `.claude/skills/rf-security/tools/audit.mjs`, `.claude/skills/rf-security/tools/guard-hook.mjs`.

Selected declarations and module names in source order include `TOOLS`, `SKILL`, `UPSTREAM`, `REPO`, `runsRoot`, `markerPath`, `readJson`, `exists`, `readUpstream`, `writeNew`, `writeJsonNew`, `writeFile`, `writeJson`, `keepBefore`, `encodeSegment`, `coverageId`.


```mermaid
flowchart TD
    N0["echo source tree"] --> N1["Root"] --> N2["package.json"] --> N3["echo"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["echo"] --> N1["Selected code"] --> N2["lib.mjs"]
```

## Source coverage

This directory contains 252 tracked paths outside nested package directories. The index found declarations in 6. The following files have the most matches. Counts include fields and test helpers.

- `.claude/skills/rf-security/tools/audit.mjs` · 96 matches
- `.claude/skills/rf-agent-docs/check.mjs` · 58 matches
- `.claude/skills/rf-security/upstream/validate-coverage-ledger.cjs` · 55 matches
- `.claude/skills/rf-security/upstream/validate-findings.cjs` · 39 matches

## Read the implementation

Source `echo/.claude/skills/rf-security/tools/lib.mjs:2`

```mjs
import { spawnSync } from 'node:child_process'
import fs from 'node:fs'
import os from 'node:os'
import path from 'node:path'
```

Source `echo/.claude/skills/rf-security/tools/lib.mjs:7`

```mjs
export const TOOLS = import.meta.dirname
export const SKILL = path.dirname(TOOLS)
export const UPSTREAM = path.join(SKILL, 'upstream')
export const REPO = path.resolve(SKILL, '../../..')
```

Source `echo/.claude/skills/rf-security/tools/lib.mjs:13`

```mjs
export const runsRoot = () =>
  process.env.RF_SECURITY_RUNS ?? path.join(os.homedir(), '.rocketflare', 'security-runs')
export const markerPath = () => path.join(runsRoot(), '.active')
```

## Verification

Declared script names include `dev`, `dev:stop`, `dev:status`, `dev:tunnel`, `dev:db:up`, `dev:db:down`, `dev:db:status`, `bootstrap`, `design:docs`, `design:lint`, `examples`, `map`.

**Scope check.** Use `package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[echo](00-overview.md) · [Local index](README.md) · [Next chapter](03-echo-cli.md)
