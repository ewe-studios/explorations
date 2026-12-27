# @launch/evals

Developer-run eval suites for the kit's chat and agents (vitest-evals on vitest 4, in-process targets over apps/web). Run locally with `pnpm eval`; never part of the gate.

Source `rocketflare-launch/apps/evals/package.json:1`. This page covers `apps/evals` at `64f8d882090a`.

## Where the code lives

`apps/evals/kit/index.ts`, `apps/evals/scripts/lib.mjs`, `apps/evals/setup.ts`, `apps/evals/global-setup.ts`, `apps/evals/vitest.config.ts`, `apps/evals/vitest.unit.config.ts`.

Selected declarations and module names in source order include `suiteId`, `extractCases`, `runHeader`, `baselinesFrom`, `scoreIndex`, `compareScores`, `renderSummary`, `renderComparison`, `parseArgs`, `setup`.


```mermaid
flowchart TD
    N0["rocketflare-launch source tree"] --> N1["apps/evals"] --> N2["package.json"] --> N3["@launch/evals"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@launch/shared`.

Declared dependencies include `@launch/shared`, `drizzle-orm`, `zod`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@launch/evals"] --> N1["@launch/shared"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [rocketflare-launch / @launch/shared](06-launch-shared.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 36 tracked paths outside nested package directories. The index found declarations in 19. The following files have the most matches. Counts include fields and test helpers.

- `apps/evals/kit/transcript.ts` · 23 matches
- `apps/evals/kit/scoring.ts` · 22 matches
- `apps/evals/kit/judges.ts` · 20 matches
- `apps/evals/scripts/eval.mjs` · 18 matches

## Read the implementation

Source `rocketflare-launch/apps/evals/kit/index.ts:5`

```ts
export { agentHarness } from './agent-target'
export { chatHarness } from './chat-target'
export { loadDataset, parseDataset } from './dataset'
export { type DescribeCasesOptions, describeCases } from './describe'
```

Source `rocketflare-launch/apps/evals/scripts/lib.mjs:6`

```mjs
import path from 'node:path'

/** `…/suites/chat/knowledge.eval.ts` → `chat-knowledge` — the baseline file name and the suite key. */
export function suiteId(file) {
```

Source `rocketflare-launch/apps/evals/kit/index.ts:9`

```ts
export {
  EVAL_JUDGE_MODEL,
  EVAL_JUDGE_PROVIDER,
  EVAL_MODEL,
```

## Verification

Start with `apps/evals/tests/compare.test.ts`, `apps/evals/tests/datasets.test.ts`, `apps/evals/tests/scoring.test.ts`, `apps/evals/tests/transcript.test.ts`.

Declared script names include `eval`, `eval:baseline`, `eval:view`, `typecheck`, `test`.

**Integration check.** Resolve `@launch/shared` in the environment that builds `@launch/evals`. Record the version before comparing results across deployments.

## Continue

[rocketflare-launch](00-overview.md) · [Local index](README.md) · [Next chapter](05-launch-web.md)
