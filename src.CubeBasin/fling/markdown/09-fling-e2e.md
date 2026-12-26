# @fling/e2e

Exercises complete scenarios through the command line.

Source `fling/packages/e2e/package.json:1`. This page covers `packages/e2e` at `22f3b9d0bb80`.

## Where the code lives

`packages/e2e/src/cli.ts`, `packages/e2e/src/local.ts`, `packages/e2e/src/sign-in.ts`, `packages/e2e/src/scenario.ts`.

Selected declarations and module names in source order include `REPO`, `CliOptions`, `runCli`, `runCliOutcome`, `Session`, `cookiePairs`, `devSession`, `devLogin`, `ScenarioOptions`, `ScenarioError`, `runScenario`.


```mermaid
flowchart TD
    N0["fling source tree"] --> N1["packages/e2e"] --> N2["package.json"] --> N3["@fling/e2e"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@fling/doc`, `@fling/shared`.

Declared dependencies include `@fling/doc`, `@fling/shared`, `fflate`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@fling/e2e"] --> N1["@fling/doc"]
```

## Read the implementation

Source `fling/packages/e2e/src/cli.ts:6`

```ts
import { execFile } from 'node:child_process'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'
```

Source `fling/packages/e2e/src/local.ts:31`

```ts
import { type ChildProcess, spawn } from 'node:child_process'
import { randomBytes } from 'node:crypto'
import { mkdtempSync, rmSync } from 'node:fs'
import { createServer } from 'node:net'
```

Source `fling/packages/e2e/src/cli.ts:10`

```ts
export const REPO = fileURLToPath(new URL('../../../', import.meta.url))
const TSX = join(REPO, 'node_modules', '.bin', 'tsx')
const CLI = join(REPO, 'apps', 'cli', 'src', 'cli.ts')
```

## Verification

Declared script names include `e2e`, `typecheck`, `test`, `build`.

**Integration check.** Resolve `@fling/doc` in the environment that builds `@fling/e2e`. Record the version before comparing results across deployments.

## Continue

[fling](00-overview.md) · [Local index](README.md) · [Next chapter](10-fling-shared.md)
