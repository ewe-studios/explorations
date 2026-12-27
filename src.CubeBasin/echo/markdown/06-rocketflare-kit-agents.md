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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-ai](07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-mcp](14-rocketflare-kit-mcp.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-platform-cloudflare](15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](16-rocketflare-kit-sdk.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-ui](19-rocketflare-kit-ui.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/shared](22-rocketflare-shared.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](../../rocketflare/markdown/07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](../../rocketflare/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](../../rocketflare/markdown/10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-mcp](../../rocketflare/markdown/14-rocketflare-kit-mcp.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-platform-cloudflare](../../rocketflare/markdown/15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](../../rocketflare/markdown/16-rocketflare-kit-sdk.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ui](../../rocketflare/markdown/19-rocketflare-kit-ui.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/shared](../../rocketflare/markdown/21-rocketflare-shared.md) · `devDependencies` · `workspace:*`

### Manifests that reference this package

- [echo / @echo/evals](04-echo-evals.md) · `dependencies` · `workspace:*`
- [echo / @echo/web](05-echo-web.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-ai](07-rocketflare-kit-ai.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-evals](11-rocketflare-kit-evals.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-integrations](13-rocketflare-kit-integrations.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-mcp](14-rocketflare-kit-mcp.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-platform-cloudflare](15-rocketflare-kit-platform-cloudflare.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-tools](18-rocketflare-kit-tools.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/evals](../../rocketflare/markdown/04-rocketflare-evals.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](../../rocketflare/markdown/07-rocketflare-kit-ai.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](../../rocketflare/markdown/10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-evals](../../rocketflare/markdown/11-rocketflare-kit-evals.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-integrations](../../rocketflare/markdown/13-rocketflare-kit-integrations.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-mcp](../../rocketflare/markdown/14-rocketflare-kit-mcp.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-platform-cloudflare](../../rocketflare/markdown/15-rocketflare-kit-platform-cloudflare.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](../../rocketflare/markdown/16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-tools](../../rocketflare/markdown/18-rocketflare-kit-tools.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/web](../../rocketflare/markdown/05-rocketflare-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 133 tracked paths outside nested package directories. The index found declarations in 120. The following files have the most matches. Counts include fields and test helpers.

- `packages/kit-agents/src/runs/internal/runs.ts` · 104 matches
- `packages/kit-agents/src/runtime/internal/replay.ts` · 100 matches
- `packages/kit-agents/src/definition.ts` · 71 matches
- `packages/kit-agents/src/runtime/internal/decisions.ts` · 64 matches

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
