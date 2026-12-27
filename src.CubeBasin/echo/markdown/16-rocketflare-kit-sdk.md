# @rocketflare/kit-sdk

Exposes the contexts and tool definitions a plugin receives from its host.

Source `echo/packages/kit-sdk/package.json:1`. This page covers `packages/kit-sdk` at `68a5dd9c3f3d`.

## Where the code lives

`packages/kit-sdk/src/ai.ts`, `packages/kit-sdk/src/db.ts`, `packages/kit-sdk/src/auth.ts`, `packages/kit-sdk/src/chat.ts`, `packages/kit-sdk/src/emit.ts`, `packages/kit-sdk/src/http.ts`.

Selected declarations and module names in source order include `AgentToolContext`, `ToolCtx`, `toolCtx`, `DefinedTool`, `defineTool`, `AgentCtx`, `PluginToolLoopOptions`, `PluginStructuredOptions`, `agentCtx`, `chatModelAvailable`, `ChatModelContext`, `PluginAgent`, `AgentSummary`, `listAgents`, `listBindableAgents`, `StructuredCallOptions`.


```mermaid
flowchart TD
    N0["echo source tree"] --> N1["packages/kit-sdk"] --> N2["package.json"] --> N3["@rocketflare/kit-sdk"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`, `@rocketflare/kit-integrations`, `@rocketflare/kit-ui`.

Other manifests here that declare this name include `@echo/web`, `@rocketflare/kit-examples`, `@rocketflare/kit-testkit`, `@rocketflare/kit-tools`, `@rocketflare/plugin-example-feature`, `@rocketflare/plugin-global-search`.

Declared dependencies include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`, `@rocketflare/kit-integrations`, `@rocketflare/kit-ui`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@echo/web"] --> N1["@rocketflare/kit-sdk"] --> N2["@rocketflare/kit-agents"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-ai](07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-integrations](13-rocketflare-kit-integrations.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-platform-cloudflare](15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-ui](19-rocketflare-kit-ui.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/shared](22-rocketflare-shared.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](../../rocketflare/markdown/06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](../../rocketflare/markdown/07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](../../rocketflare/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](../../rocketflare/markdown/10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-integrations](../../rocketflare/markdown/13-rocketflare-kit-integrations.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-platform-cloudflare](../../rocketflare/markdown/15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ui](../../rocketflare/markdown/19-rocketflare-kit-ui.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/shared](../../rocketflare/markdown/21-rocketflare-shared.md) · `devDependencies` · `workspace:*`

### Manifests that reference this package

- [echo / @echo/web](05-echo-web.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-ai](07-rocketflare-kit-ai.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-examples](12-rocketflare-kit-examples.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-platform-cloudflare](15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-tools](18-rocketflare-kit-tools.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-ui](19-rocketflare-kit-ui.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/plugin-example-feature](20-rocketflare-plugin-example-feature.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/plugin-global-search](21-rocketflare-plugin-global-search.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](../../rocketflare/markdown/06-rocketflare-kit-agents.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](../../rocketflare/markdown/07-rocketflare-kit-ai.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](../../rocketflare/markdown/10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-examples](../../rocketflare/markdown/12-rocketflare-kit-examples.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-platform-cloudflare](../../rocketflare/markdown/15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-tools](../../rocketflare/markdown/18-rocketflare-kit-tools.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ui](../../rocketflare/markdown/19-rocketflare-kit-ui.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/plugin-example-feature](../../rocketflare/markdown/20-rocketflare-plugin-example-feature.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/web](../../rocketflare/markdown/05-rocketflare-web.md) · `dependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-analytics](../../rocketflare-plugins/markdown/03-rocketflare-plugin-analytics.md) · `dependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-connectors](../../rocketflare-plugins/markdown/04-rocketflare-plugin-connectors.md) · `dependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-freeagent](../../rocketflare-plugins/markdown/05-rocketflare-plugin-freeagent.md) · `dependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-global-search](../../rocketflare-plugins/markdown/06-rocketflare-plugin-global-search.md) · `dependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-guide](../../rocketflare-plugins/markdown/07-rocketflare-plugin-guide.md) · `dependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-inbox](../../rocketflare-plugins/markdown/08-rocketflare-plugin-inbox.md) · `dependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-issue-reports](../../rocketflare-plugins/markdown/09-rocketflare-plugin-issue-reports.md) · `dependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-m365](../../rocketflare-plugins/markdown/10-rocketflare-plugin-m365.md) · `dependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-web-knowledge](../../rocketflare-plugins/markdown/11-rocketflare-plugin-web-knowledge.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 79 tracked paths outside nested package directories. The index found declarations in 64. The following files have the most matches. Counts include fields and test helpers.

- `packages/kit-sdk/src/plugin-types.ts` · 107 matches
- `packages/kit-sdk/src/ai.ts` · 96 matches
- `packages/kit-sdk/src/knowledge.ts` · 90 matches
- `packages/kit-sdk/src/http.ts` · 65 matches

## Read the implementation

Source `echo/packages/kit-sdk/src/ai.ts:25`

```ts
import {
  type AgentContext,
  type AgentDefinition,
  type AgentInterruptAnswer,
```

Source `echo/packages/kit-sdk/src/ai.ts:32`

```ts
import { activeToolAudit } from '@rocketflare/kit-agents/governance/internal/tool-notes'
import type { AgentDecide } from '@rocketflare/kit-agents/runtime/internal/decisions'
import type { AgentToolContext as CoreAgentToolContext } from '@rocketflare/kit-ai/knowledge/tools'
import {
```

Source `echo/packages/kit-sdk/src/ai.ts:42`

```ts
import {
  AiImageRefusedError,
  assertImagesAllowed,
  DEFAULT_IMAGE_MAX_BYTES,
```

## Verification

Start with `packages/kit-sdk/tests/api/agent-ingest.test.ts`, `packages/kit-sdk/tests/api/context-forms.test.ts`, `packages/kit-sdk/tests/api/integrations-context.test.ts`, `packages/kit-sdk/tests/api/knowledge-reads.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@echo/web` when changing `@rocketflare/kit-sdk`. A package test can pass while its caller still expects the earlier interface.

## Continue

[echo](00-overview.md) · [Local index](README.md) · [Next chapter](17-rocketflare-kit-testkit.md)
