# @rocketflare/kit-ai

Assembles tools and knowledge sources for the agent runtime.

Source `rocketflare/packages/kit-ai/package.json:1`. This page covers `packages/kit-ai` at `9d7205085f79`.

## Where the code lives

`packages/kit-ai/src/knowledge/tools/index.ts`, `packages/kit-ai/src/unit.ts`, `packages/kit-ai/src/config.ts`, `packages/kit-ai/src/schema.ts`, `packages/kit-ai/src/relations.ts`, `packages/kit-ai/src/registry.test-d.ts`.

Selected declarations and module names in source order include `buildAgentTools`, `assembleAgentTools`, `ownTool`, `knowledgeRegistered`, `unitOfTool`, `openUnits`, `CORE_TOOL_NAMES`, `admittedPluginTools`, `toolsFor`, `pluginTools`, `pluginKnowledgeSources`.


```mermaid
flowchart TD
    N0["rocketflare source tree"] --> N1["packages/kit-ai"] --> N2["package.json"] --> N3["@rocketflare/kit-ai"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-contracts`, `@rocketflare/kit-core`.

Other manifests here that declare this name include `@rocketflare/evals`, `@rocketflare/web`, `@rocketflare/kit-agents`, `@rocketflare/kit-evals`, `@rocketflare/kit-integrations`, `@rocketflare/kit-mcp`, `@rocketflare/kit-platform-cloudflare`, `@rocketflare/kit-sdk`, `@rocketflare/kit-testkit`, `@rocketflare/kit-tools`.

Declared dependencies include `@ag-ui/encoder`, `@anthropic-ai/sdk`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/evals"] --> N1["@rocketflare/kit-ai"] --> N2["@ag-ui/encoder"]
```

## Read the implementation

Source `rocketflare/packages/kit-ai/src/knowledge/tools/index.ts:19`

```ts
import { KNOWLEDGE_TOOLS } from '@rocketflare/kit-contracts/ai/embeddings'
import { MCP_TOOL_NAME_PATTERN } from '@rocketflare/kit-contracts/mcp'
import { started } from '@rocketflare/kit-core/db/internal/in-order'
import { tenantFeatures } from '@rocketflare/kit-core/features/internal/features'
```

Source `rocketflare/packages/kit-ai/src/knowledge/tools/index.ts:23`

```ts
import { loggerFor } from '@rocketflare/kit-core/observability/logger'
import type { AccessScope } from '@rocketflare/kit-core/permissions/internal/access-sql'
import { isGovernedUnit, KIT_UNIT_IDS } from '@rocketflare/kit-core/units/units'
import type { Tool, ToolSurface } from '../../tool-loop/agent-loop'
```

Source `rocketflare/packages/kit-ai/src/knowledge/tools/index.ts:27`

```ts
import type { AgentToolContext, ToolSourceUnit } from '../../tool-loop/internal/context'
import { refuseUnansweredEgress } from '../../tool-loop/internal/egress-required'
import { refuseChatTrifecta } from '../../tool-loop/internal/governance'
import {
```

## Verification

Start with `packages/kit-ai/tests/api/access-visibility.test.ts`, `packages/kit-ai/tests/api/agent-models.test.ts`, `packages/kit-ai/tests/api/agent-tools.test.ts`, `packages/kit-ai/tests/api/agui-run.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@rocketflare/evals` when changing `@rocketflare/kit-ai`. A package test can pass while its caller still expects the earlier interface.

## Continue

[rocketflare](00-overview.md) · [Local index](README.md) · [Next chapter](08-rocketflare-kit-cli.md)
