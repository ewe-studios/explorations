# @rocketflare/evals

Developer-run eval suites for the app's chat and agents (vitest-evals on vitest 4, in-process targets over apps/web). Run locally with `pnpm eval`; never part of the gate.

Source `rocketflare/apps/evals/package.json:1`. This page covers `apps/evals` at `9d7205085f79`.

## Where the code lives

`apps/evals/scripts/lib.mjs`, `apps/evals/setup.ts`, `apps/evals/global-setup.ts`, `apps/evals/vitest.config.ts`, `apps/evals/vitest.unit.config.ts`, `apps/evals/scripts/eval.mjs`.

Selected declarations and module names in source order include `suiteId`, `extractCases`, `runHeader`, `baselinesFrom`, `scoreIndex`, `compareScores`, `renderSummary`, `medianOf`, `EVAL_RERANKERS`, `renderComparison`, `parseArgs`.


```mermaid
flowchart TD
    N0["rocketflare source tree"] --> N1["apps/evals"] --> N2["package.json"] --> N3["@rocketflare/evals"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`, `@rocketflare/kit-evals`, `@rocketflare/kit-platform-cloudflare`, `@rocketflare/kit-testkit`, `@rocketflare/kit-tools`, `@rocketflare/shared`.

Declared dependencies include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`, `@rocketflare/kit-evals`, `@rocketflare/kit-platform-cloudflare`, `@rocketflare/kit-testkit`, `@rocketflare/kit-tools`, `@rocketflare/shared`, `drizzle-orm`, `zod`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/evals"] --> N1["@rocketflare/kit-agents"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-agents](../../echo/markdown/06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-ai](../../echo/markdown/07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-contracts](../../echo/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](../../echo/markdown/10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-evals](../../echo/markdown/11-rocketflare-kit-evals.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-platform-cloudflare](../../echo/markdown/15-rocketflare-kit-platform-cloudflare.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](../../echo/markdown/17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-tools](../../echo/markdown/18-rocketflare-kit-tools.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/shared](../../echo/markdown/22-rocketflare-shared.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-evals](11-rocketflare-kit-evals.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-platform-cloudflare](15-rocketflare-kit-platform-cloudflare.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-tools](18-rocketflare-kit-tools.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/shared](21-rocketflare-shared.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 74 tracked paths outside nested package directories. The index found declarations in 12. The following files have the most matches. Counts include fields and test helpers.

- `apps/evals/scripts/eval.mjs` · 19 matches
- `apps/evals/scripts/lib.mjs` · 14 matches
- `apps/evals/suites/knowledge/retrieval.eval.ts` · 3 matches
- `apps/evals/suites/knowledge/facts.eval.ts` · 3 matches

## Read the implementation

Source `rocketflare/apps/evals/scripts/lib.mjs:6`

```mjs
import path from 'node:path'

/** `…/suites/chat/knowledge.eval.ts` → `chat-knowledge` — the baseline file name and the suite key. */
export function suiteId(file) {
```

Source `rocketflare/apps/evals/scripts/lib.mjs:17`

```mjs
const num = v => (typeof v === 'number' && Number.isFinite(v) ? v : null)

/**
 * One row per eval case: `{ suite, id, status, avgScore, scores: { judge: score|null }, rationales,
```

Source `rocketflare/apps/evals/scripts/lib.mjs:23`

```mjs
export function extractCases(report) {
  const rows = []
  for (const file of report.testResults ?? []) {
    const suite = suiteId(file.name)
```

## Verification

Start with `apps/evals/tests/compare.test.ts`, `apps/evals/tests/datasets.test.ts`.

Declared script names include `eval`, `eval:baseline`, `eval:view`, `typecheck`, `test`.

**Integration check.** Resolve `@rocketflare/kit-agents` in the environment that builds `@rocketflare/evals`. Record the version before comparing results across deployments.

## Continue

[rocketflare](00-overview.md) · [Local index](README.md) · [Next chapter](05-rocketflare-web.md)
