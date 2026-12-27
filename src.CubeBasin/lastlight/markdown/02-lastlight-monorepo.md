# lastlight-monorepo

Last Light runs software automation workflows. Its dispatcher offers a useful event boundary for an engineering analytics product.

Source `lastlight/package.json:1`. This page covers `.` at `d3fc2143434c`.

## Where the code lives

`scripts/lint-import-boundaries.mjs`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["Root"] --> N2["package.json"] --> N3["lastlight-monorepo"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["lastlight-monorepo"] --> N1["Selected code"] --> N2["lint-import-boundaries.mjs"]
```

## Source coverage

This directory contains 189 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `scripts/lint-import-boundaries.mjs` · 8 matches

## Read the implementation

Source `lastlight/scripts/lint-import-boundaries.mjs:21`

```mjs
import { readdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join, relative, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { isBuiltin } from "node:module";
```

Source `lastlight/scripts/lint-import-boundaries.mjs:26`

```mjs
const repoRoot = resolve(dirname(fileURLToPath(import.meta.url)), "..");

const RULE_SETS = {
  server: {
```

Source `lastlight/scripts/lint-import-boundaries.mjs:161`

```mjs
const mode = process.argv[2];
const set = RULE_SETS[mode];
if (!set) {
  console.error(`usage: lint-import-boundaries.mjs <${Object.keys(RULE_SETS).join("|")}>`);
```

## Verification

Declared script names include `build`, `typecheck`, `test`, `check`, `dev`, `cli`, `compose`, `sandbox:build`, `sandbox:build-qa`.

**Scope check.** Use `package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](03-lastlight-deploy-tools.md)
