# @rocketflare/kit-agents

Tracks agent runs and schedules recovery of abandoned work.

Source `echo/packages/kit-agents/package.json:1`. This page covers `packages/kit-agents` at `68a5dd9c3f3d`.

## Where the code lives

`packages/kit-agents/src/unit.ts`, `packages/kit-agents/src/config.ts`, `packages/kit-agents/src/schema.ts`, `packages/kit-agents/src/relations.ts`, `packages/kit-agents/src/definition.ts`, `packages/kit-agents/src/supplements.ts`.

Selected declarations and module names in source order include `sweepLostRunsTask`, `DEFAULT_AGENT_SWEEP_CRON`, `KitAgentsUnitOptions`, `createKitAgentsUnit`, `AgentDirectoryMissingError`, `agentDirectoryOf`, `agentsConfig`, `AgentsSliceConfig`, `AgentsConfig`, `agentsUserRelations`, `agentsTenantRelations`, `agentsAiUsageRelations`.


```mermaid
flowchart TD
    N0["echo source tree"] --> N1["packages/kit-agents"] --> N2["package.json"] --> N3["@rocketflare/kit-agents"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`.

Other manifests here that declare this name include `@echo/evals`, `@echo/web`, `@rocketflare/kit-evals`, `@rocketflare/kit-integrations`, `@rocketflare/kit-mcp`, `@rocketflare/kit-platform-cloudflare`, `@rocketflare/kit-sdk`, `@rocketflare/kit-testkit`, `@rocketflare/kit-tools`.

Declared dependencies include `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@echo/evals"] --> N1["@rocketflare/kit-agents"] --> N2["@rocketflare/kit-ai"]
```

## Read the implementation

Source `echo/packages/kit-agents/src/unit.ts:13`

```ts
import type { PromptDefinition } from '@rocketflare/kit-contracts/ai/prompts'
import { KIT_HOURLY_CRON, type ScheduledTask } from '@rocketflare/kit-core/jobs/internal/scheduled'
import { roleMatrixOf } from '@rocketflare/kit-core/permissions/internal'
import { type CoreUnit, KIT_UNIT_IDS } from '@rocketflare/kit-core/units/units'
```

Source `echo/packages/kit-agents/src/config.ts:9`

```ts
import type { AiConfig } from '@rocketflare/kit-ai/config'
import { configSlice, type SliceConfig } from '@rocketflare/kit-core/config/build'
import {
  optionalBoolean,
```

Source `echo/packages/kit-agents/src/unit.ts:17`

```ts
import type { AgentDirectory, AnyAgentDefinition } from './definition'
import { runPruneAuditEvents } from './governance/audit-retention'
import { homeAgents } from './runs/home'
import { cancelIdleRuns } from './runs/internal/runs'
```

## Verification

Start with `packages/kit-agents/tests/api/actor-record-mutations.test.ts`, `packages/kit-agents/tests/api/agent-audit.test.ts`, `packages/kit-agents/tests/api/agent-autonomy.test.ts`, `packages/kit-agents/tests/api/agent-children.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@echo/evals` when changing `@rocketflare/kit-agents`. A package test can pass while its caller still expects the earlier interface.

## Continue

[echo](00-overview.md) · [Local index](README.md) · [Next chapter](07-rocketflare-kit-ai.md)
