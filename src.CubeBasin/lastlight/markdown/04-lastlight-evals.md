# lastlight-evals

Eval harness for Last Light workflows — drives the real production workflows against a mocked GitHub and grades deterministically (SWE-bench compatible).

Source `lastlight/apps/evals/package.json:1`. This page covers `apps/evals` at `d3fc2143434c`.

## Where the code lives

`apps/evals/vitest.config.ts`, `apps/evals/src/arm.ts`, `apps/evals/src/env.ts`, `apps/evals/src/run.ts`, `apps/evals/src/init.ts`, `apps/evals/src/pool.ts`.

Selected declarations and module names in source order include `MutableContext`, `PreparedModels`, `Arm`, `modelsArm`, `configArm`, `releaseOverlayGuard`, `setModelsPath`, `loadDotEnv`, `hasProviderKey`, `ModelRate`, `ModelEntry`, `evalModels`, `compareModels`, `modelLabels`, `modelCost`, `familyForId`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["apps/evals"] --> N2["package.json"] --> N3["lastlight-evals"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `lastlight-code-facts`, `lastlight-core`, `lastlight-shared`, `lastlight-workflow-engine`.

Declared dependencies include `@clack/prompts`, `chalk`, `lastlight-code-facts`, `lastlight-core`, `lastlight-shared`, `lastlight-workflow-engine`, `yaml`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["lastlight-evals"] --> N1["@clack/prompts"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [lastlight / agentic-pi](07-agentic-pi.md) · `devDependencies` · `workspace:*`
- [lastlight / agentic-pi](07-agentic-pi.md) · `peerDependencies` · `^0.13.0`
- [lastlight / lastlight-code-facts](09-lastlight-code-facts.md) · `dependencies` · `workspace:*`
- [lastlight / lastlight-core](05-lastlight-core.md) · `dependencies` · `workspace:*`
- [lastlight / lastlight-shared](10-lastlight-shared.md) · `dependencies` · `workspace:*`
- [lastlight / lastlight-workflow-engine](11-lastlight-workflow-engine.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 160 tracked paths outside nested package directories. The index found declarations in 85. The following files have the most matches. Counts include fields and test helpers.

- `apps/evals/src/phase-replay.ts` · 233 matches
- `apps/evals/src/schema.ts` · 198 matches
- `apps/evals/src/report.ts` · 158 matches
- `apps/evals/src/micro-survey.ts` · 158 matches

## Read the implementation

Source `lastlight/apps/evals/vitest.config.ts:1`

```ts
import { defineConfig, configDefaults } from "vitest/config";

export default defineConfig({
  test: {
```

Source `lastlight/apps/evals/src/arm.ts:33`

```ts
import { basename } from "node:path";

import {
  loadMergedConfig,
```

Source `lastlight/apps/evals/src/env.ts:9`

```ts
import { readFileSync, existsSync } from "node:fs";
import { join, resolve } from "node:path";

import { parseDotEnv } from "lastlight-core/evals";
```

## Verification

Start with `apps/evals/datasets/code-fix/tests/codefix__date-range-off-by-one/date-range.test.ts`, `apps/evals/scripts/backfill-pipeline.test.ts`, `apps/evals/scripts/band.test.ts`, `apps/evals/scripts/cap-sweep.test.ts`.

Declared script names include `build`, `build:all`, `build:harness`, `build:dashboard`, `build:site`, `deploy`, `dev:dashboard`, `eval`, `eval:compare`, `serve`, `init`, `test`.

**Integration check.** Resolve `@clack/prompts` in the environment that builds `lastlight-evals`. Record the version before comparing results across deployments.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](05-lastlight-core.md)
