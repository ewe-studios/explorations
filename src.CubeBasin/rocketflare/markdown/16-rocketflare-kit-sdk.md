# @rocketflare/kit-sdk

Exposes the contexts and tool definitions a plugin receives from its host.

Source `rocketflare/packages/kit-sdk/package.json:1`. This page covers `packages/kit-sdk` at `9d7205085f79`.

## Where the code lives

`packages/kit-sdk/src/ai.ts`, `packages/kit-sdk/src/db.ts`, `packages/kit-sdk/src/auth.ts`, `packages/kit-sdk/src/chat.ts`, `packages/kit-sdk/src/emit.ts`, `packages/kit-sdk/src/http.ts`.

Selected declarations and module names in source order include `AgentToolContext`, `ToolCtx`, `toolCtx`, `DefinedTool`, `defineTool`, `ChatContextInput`, `defineChatContext`, `AgentCtx`, `PluginToolLoopOptions`, `PluginStructuredOptions`, `agentCtx`, `chatModelAvailable`, `ChatModelContext`, `PluginAgent`, `AgentSummary`, `listAgents`.


```mermaid
flowchart TD
    N0["rocketflare source tree"] --> N1["packages/kit-sdk"] --> N2["package.json"] --> N3["@rocketflare/kit-sdk"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`, `@rocketflare/kit-integrations`, `@rocketflare/kit-ui`.

Other manifests here that declare this name include `@rocketflare/web`, `@rocketflare/kit-examples`, `@rocketflare/kit-testkit`, `@rocketflare/kit-tools`, `@rocketflare/plugin-example-feature`.

Declared dependencies include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`, `@rocketflare/kit-integrations`, `@rocketflare/kit-ui`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/web"] --> N1["@rocketflare/kit-sdk"] --> N2["@rocketflare/kit-agents"]
```

## Read the implementation

Source `rocketflare/packages/kit-sdk/src/ai.ts:25`

```ts
import {
  type AgentContext,
  type AgentDefinition,
  type AgentInterruptAnswer,
```

Source `rocketflare/packages/kit-sdk/src/ai.ts:32`

```ts
import { activeToolAudit } from '@rocketflare/kit-agents/governance/internal/tool-notes'
import type { AgentDecide } from '@rocketflare/kit-agents/runtime/internal/decisions'
import type { AgentToolContext as CoreAgentToolContext } from '@rocketflare/kit-ai/knowledge/tools'
import {
```

Source `rocketflare/packages/kit-sdk/src/ai.ts:42`

```ts
import {
  AiImageRefusedError,
  assertImagesAllowed,
  DEFAULT_IMAGE_MAX_BYTES,
```

## Verification

Start with `packages/kit-sdk/tests/api/agent-ingest.test.ts`, `packages/kit-sdk/tests/api/approval-card.test.ts`, `packages/kit-sdk/tests/api/chat-contexts.test.ts`, `packages/kit-sdk/tests/api/chat-turn-person.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@rocketflare/web` when changing `@rocketflare/kit-sdk`. A package test can pass while its caller still expects the earlier interface.

## Continue

[rocketflare](00-overview.md) · [Local index](README.md) · [Next chapter](17-rocketflare-kit-testkit.md)
