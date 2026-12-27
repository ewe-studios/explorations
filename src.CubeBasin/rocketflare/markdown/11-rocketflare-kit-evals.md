# @rocketflare/kit-evals

Selects model and judge settings for evaluation runs.

Source `rocketflare/packages/kit-evals/package.json:1`. This page covers `packages/kit-evals` at `9d7205085f79`.

## Where the code lives

`packages/kit-evals/src/index.ts`, `packages/kit-evals/src/env.ts`, `packages/kit-evals/src/facts.ts`, `packages/kit-evals/src/spend.ts`, `packages/kit-evals/src/corpus.ts`, `packages/kit-evals/src/judges.ts`.

Selected declarations and module names in source order include `EVAL_MODEL`, `EVAL_JUDGE_MODEL`, `EVAL_PROVIDER`, `EVAL_JUDGE_PROVIDER`, `EVAL_RERANK`, `EVAL_CONTEXT`, `EVAL_TENANT`, `evalSkipReason`, `skipEvals`, `evalWorkerEnv`, `workersAiRestBinding`, `evalConfig`.


```mermaid
flowchart TD
    N0["rocketflare source tree"] --> N1["packages/kit-evals"] --> N2["package.json"] --> N3["@rocketflare/kit-evals"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`, `@rocketflare/kit-platform-cloudflare`, `@rocketflare/kit-testkit`.

Other manifests here that declare this name include `@rocketflare/evals`.

Declared dependencies include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`, `@rocketflare/kit-platform-cloudflare`, `@rocketflare/kit-testkit`, `vitest-evals`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/evals"] --> N1["@rocketflare/kit-evals"] --> N2["@rocketflare/kit-agents"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-agents](../../echo/markdown/06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-ai](../../echo/markdown/07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-contracts](../../echo/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](../../echo/markdown/10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-platform-cloudflare](../../echo/markdown/15-rocketflare-kit-platform-cloudflare.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](../../echo/markdown/17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-platform-cloudflare](15-rocketflare-kit-platform-cloudflare.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [echo / @echo/evals](../../echo/markdown/04-echo-evals.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/evals](04-rocketflare-evals.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 30 tracked paths outside nested package directories. The index found declarations in 21. The following files have the most matches. Counts include fields and test helpers.

- `packages/kit-evals/src/scoring.ts` · 71 matches
- `packages/kit-evals/src/facts.ts` · 47 matches
- `packages/kit-evals/src/corpus.ts` · 31 matches
- `packages/kit-evals/src/transcript.ts` · 23 matches

## Read the implementation

Source `rocketflare/packages/kit-evals/src/index.ts:8`

```ts
export {
  type ChatClientOptions,
  createChatClient,
} from '@rocketflare/kit-ai/models/internal/client'
```

Source `rocketflare/packages/kit-evals/src/env.ts:14`

```ts
import type { ModelRuntime } from '@rocketflare/kit-core/platform/types'
import {
  createTestEnv,
  type TestEnv,
```

Source `rocketflare/packages/kit-evals/src/index.ts:12`

```ts
export type { ChatClient } from '@rocketflare/kit-ai/models/types'
// The eval scope an app's own target's spans carry, as the kit's targets' do.
export { withEvalScope } from '@rocketflare/kit-core/observability/internal/context'
export { type AgentHarnessOptions, agentHarness } from './agent-target'
```

## Verification

Start with `packages/kit-evals/tests/evals/conflict-chat.test.ts`, `packages/kit-evals/tests/evals/corpus.test.ts`, `packages/kit-evals/tests/evals/facts.test.ts`, `packages/kit-evals/tests/evals/harness-hooks.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@rocketflare/evals` when changing `@rocketflare/kit-evals`. A package test can pass while its caller still expects the earlier interface.

## Continue

[rocketflare](00-overview.md) · [Local index](README.md) · [Next chapter](12-rocketflare-kit-examples.md)
