# @rocketflare/kit-ai

Assembles tools and knowledge sources for the agent runtime.

Source `echo/packages/kit-ai/package.json:1`. This page covers `packages/kit-ai` at `68a5dd9c3f3d`.

## Where the code lives

`packages/kit-ai/src/knowledge/tools/index.ts`, `packages/kit-ai/src/unit.ts`, `packages/kit-ai/src/config.ts`, `packages/kit-ai/src/schema.ts`, `packages/kit-ai/src/relations.ts`, `packages/kit-ai/src/registry.test-d.ts`.

Selected declarations and module names in source order include `buildAgentTools`, `assembleAgentTools`, `ownTool`, `knowledgeRegistered`, `unitOfTool`, `openUnits`, `CORE_TOOL_NAMES`, `admittedPluginTools`, `toolsFor`, `pluginTools`, `pluginKnowledgeSources`.


```mermaid
flowchart TD
    N0["echo source tree"] --> N1["packages/kit-ai"] --> N2["package.json"] --> N3["@rocketflare/kit-ai"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-contracts`, `@rocketflare/kit-core`.

Other manifests here that declare this name include `@echo/evals`, `@echo/web`, `@rocketflare/kit-agents`, `@rocketflare/kit-evals`, `@rocketflare/kit-integrations`, `@rocketflare/kit-mcp`, `@rocketflare/kit-platform-cloudflare`, `@rocketflare/kit-sdk`, `@rocketflare/kit-testkit`, `@rocketflare/kit-tools`.

Declared dependencies include `@ag-ui/encoder`, `@anthropic-ai/sdk`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@echo/evals"] --> N1["@rocketflare/kit-ai"] --> N2["@ag-ui/encoder"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-platform-cloudflare](15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](16-rocketflare-kit-sdk.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-tools](18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/shared](22-rocketflare-shared.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](../../rocketflare/markdown/06-rocketflare-kit-agents.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](../../rocketflare/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](../../rocketflare/markdown/10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-platform-cloudflare](../../rocketflare/markdown/15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](../../rocketflare/markdown/16-rocketflare-kit-sdk.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-tools](../../rocketflare/markdown/18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/shared](../../rocketflare/markdown/21-rocketflare-shared.md) · `devDependencies` · `workspace:*`

### Manifests that reference this package

- [echo / @echo/evals](04-echo-evals.md) · `dependencies` · `workspace:*`
- [echo / @echo/web](05-echo-web.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-evals](11-rocketflare-kit-evals.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-integrations](13-rocketflare-kit-integrations.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-mcp](14-rocketflare-kit-mcp.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-platform-cloudflare](15-rocketflare-kit-platform-cloudflare.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-tools](18-rocketflare-kit-tools.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-ui](19-rocketflare-kit-ui.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/evals](../../rocketflare/markdown/04-rocketflare-evals.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](../../rocketflare/markdown/06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](../../rocketflare/markdown/10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-evals](../../rocketflare/markdown/11-rocketflare-kit-evals.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-integrations](../../rocketflare/markdown/13-rocketflare-kit-integrations.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-mcp](../../rocketflare/markdown/14-rocketflare-kit-mcp.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-platform-cloudflare](../../rocketflare/markdown/15-rocketflare-kit-platform-cloudflare.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](../../rocketflare/markdown/16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-tools](../../rocketflare/markdown/18-rocketflare-kit-tools.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ui](../../rocketflare/markdown/19-rocketflare-kit-ui.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/web](../../rocketflare/markdown/05-rocketflare-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 232 tracked paths outside nested package directories. The index found declarations in 213. The following files have the most matches. Counts include fields and test helpers.

- `packages/kit-ai/src/tool-loop/agent-loop.ts` · 223 matches
- `packages/kit-ai/src/models/internal/client.ts` · 178 matches
- `packages/kit-ai/src/knowledge/facts/internal/extract.ts` · 143 matches
- `packages/kit-ai/src/models/internal/resolve.ts` · 77 matches

## Read the implementation

Source `echo/packages/kit-ai/src/knowledge/tools/index.ts:19`

```ts
import { KNOWLEDGE_TOOLS } from '@rocketflare/kit-contracts/ai/embeddings'
import { MCP_TOOL_NAME_PATTERN } from '@rocketflare/kit-contracts/mcp'
import { started } from '@rocketflare/kit-core/db/internal/in-order'
import { tenantFeatures } from '@rocketflare/kit-core/features/internal/features'
```

Source `echo/packages/kit-ai/src/knowledge/tools/index.ts:23`

```ts
import { loggerFor } from '@rocketflare/kit-core/observability/logger'
import type { AccessScope } from '@rocketflare/kit-core/permissions/internal/access-sql'
import { isGovernedUnit, KIT_UNIT_IDS } from '@rocketflare/kit-core/units/units'
import type { Tool, ToolSurface } from '../../tool-loop/agent-loop'
```

Source `echo/packages/kit-ai/src/knowledge/tools/index.ts:27`

```ts
import type { AgentToolContext, ToolSourceUnit } from '../../tool-loop/internal/context'
import { refuseUnansweredEgress } from '../../tool-loop/internal/egress-required'
import { acts, refuseChatTrifecta } from '../../tool-loop/internal/governance'
import {
```

## Verification

Start with `packages/kit-ai/tests/api/access-visibility.test.ts`, `packages/kit-ai/tests/api/agent-models.test.ts`, `packages/kit-ai/tests/api/agent-tools.test.ts`, `packages/kit-ai/tests/api/agui-run.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@echo/evals` when changing `@rocketflare/kit-ai`. A package test can pass while its caller still expects the earlier interface.

## Continue

[echo](00-overview.md) · [Local index](README.md) · [Next chapter](08-rocketflare-kit-cli.md)
