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
