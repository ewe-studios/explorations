# fling

Fling — throw a folder of static files at a Fling server and get a link back

Source `fling/package.json:1`. This page covers `.` at `22f3b9d0bb80`.

## Where the code lives

`vitest.shared.ts`, `scripts/release.mjs`, `scripts/check-helm.mjs`, `scripts/docs-stale.mjs`, `scripts/check-names.mjs`, `scripts/check-terraform.mjs`.

Selected declarations and module names in source order include `sharedTest`, `VERSION_FILES`, `CHANGELOG`, `parseVersion`, `compareVersions`, `versionOfTag`, `setJsonVersion`, `latestReleased`, `cutChangelog`, `releaseNotes`, `mismatchedFiles`.


```mermaid
flowchart TD
    N0["fling source tree"] --> N1["Root"] --> N2["package.json"] --> N3["fling"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["fling"] --> N1["Selected code"] --> N2["vitest.shared.ts"]
```

## Source coverage

This directory contains 77 tracked paths outside nested package directories. The index found declarations in 11. The following files have the most matches. Counts include fields and test helpers.

- `scripts/release.mjs` · 19 matches
- `scripts/lib/docs-stale.mjs` · 11 matches
- `scripts/docs-stale.mjs` · 7 matches
- `scripts/check-names.mjs` · 7 matches

## Read the implementation

Source `fling/vitest.shared.ts:6`

```ts
export const sharedTest = {
  environment: 'node' as const,
  include: ['tests/**/*.test.ts'],
  testTimeout: 60_000,
```

Source `fling/scripts/release.mjs:12`

```mjs
import { readFileSync, realpathSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'
import { parseArgs } from 'node:util'
```

Source `fling/scripts/release.mjs:17`

```mjs
const ROOT = fileURLToPath(new URL('..', import.meta.url))

/** Every file that carries the release version, relative to the repository root. */
export const VERSION_FILES = [
```

## Verification

Start with `platforms/digitalocean/infra/tests/app.tftest.hcl`, `scripts/docs-stale.test.mjs`, `scripts/release.test.mjs`.

Declared script names include `dev`, `lint`, `lint:fix`, `typecheck`, `test`, `build`, `infra`, `gate`, `cli`, `e2e`, `release`.

**Scope check.** Use `package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[fling](00-overview.md) · [Local index](README.md) · [Next chapter](03-fling-edge.md)
