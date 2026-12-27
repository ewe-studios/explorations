# @rocketflare/kit-contracts

Defines shared protocol schemas and permission scopes.

Source `echo/packages/kit-contracts/package.json:1`. This page covers `packages/kit-contracts` at `68a5dd9c3f3d`.

## Where the code lives

`packages/kit-contracts/src/mcp.ts`, `packages/kit-contracts/src/home.ts`, `packages/kit-contracts/src/admin.ts`, `packages/kit-contracts/src/files.ts`, `packages/kit-contracts/src/oauth.ts`, `packages/kit-contracts/src/paths.ts`.

Selected declarations and module names in source order include `MCP_SCOPES`, `mcpScopeSchema`, `McpScope`, `MCP_TOOL_NAME_PATTERN`, `McpExposure`, `McpConnectPolicy`, `mcpSettingsSchema`, `McpSettings`, `mcpSettingsResponseSchema`, `McpSettingsResponse`, `updateMcpSettingsRequestSchema`, `UpdateMcpSettingsRequest`, `McpToolListing`, `mcpToolListResponseSchema`, `McpToolListResponse`, `McpCallOutcome`.


```mermaid
flowchart TD
    N0["echo source tree"] --> N1["packages/kit-contracts"] --> N2["package.json"] --> N3["@rocketflare/kit-contracts"]
```

## Dependency boundary

Other manifests here that declare this name include `@echo/cli`, `@echo/evals`, `@echo/web`, `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-cli`, `@rocketflare/kit-core`, `@rocketflare/kit-evals`, `@rocketflare/kit-examples`, `@rocketflare/kit-integrations`, `@rocketflare/kit-mcp`, `@rocketflare/kit-platform-cloudflare`, `@rocketflare/kit-sdk`, `@rocketflare/kit-testkit`, `@rocketflare/kit-tools`, `@rocketflare/kit-ui`, `@rocketflare/plugin-example-feature`, `@rocketflare/plugin-global-search`, `@rocketflare/shared`.



```mermaid
flowchart TD
    N0["@echo/cli"] --> N1["@rocketflare/kit-contracts"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/shared](22-rocketflare-shared.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/shared](../../rocketflare/markdown/21-rocketflare-shared.md) · `devDependencies` · `workspace:*`

### Manifests that reference this package

- [echo / @echo/cli](03-echo-cli.md) · `dependencies` · `workspace:*`
- [echo / @echo/evals](04-echo-evals.md) · `dependencies` · `workspace:*`
- [echo / @echo/web](05-echo-web.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-ai](07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-cli](08-rocketflare-kit-cli.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-evals](11-rocketflare-kit-evals.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-examples](12-rocketflare-kit-examples.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-integrations](13-rocketflare-kit-integrations.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-mcp](14-rocketflare-kit-mcp.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-platform-cloudflare](15-rocketflare-kit-platform-cloudflare.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-tools](18-rocketflare-kit-tools.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-ui](19-rocketflare-kit-ui.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/plugin-example-feature](20-rocketflare-plugin-example-feature.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/plugin-global-search](21-rocketflare-plugin-global-search.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/shared](22-rocketflare-shared.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/cli](../../rocketflare/markdown/03-rocketflare-cli.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/evals](../../rocketflare/markdown/04-rocketflare-evals.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](../../rocketflare/markdown/06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](../../rocketflare/markdown/07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-cli](../../rocketflare/markdown/08-rocketflare-kit-cli.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](../../rocketflare/markdown/10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-evals](../../rocketflare/markdown/11-rocketflare-kit-evals.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-examples](../../rocketflare/markdown/12-rocketflare-kit-examples.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-integrations](../../rocketflare/markdown/13-rocketflare-kit-integrations.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-mcp](../../rocketflare/markdown/14-rocketflare-kit-mcp.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-platform-cloudflare](../../rocketflare/markdown/15-rocketflare-kit-platform-cloudflare.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](../../rocketflare/markdown/16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-tools](../../rocketflare/markdown/18-rocketflare-kit-tools.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ui](../../rocketflare/markdown/19-rocketflare-kit-ui.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/plugin-example-feature](../../rocketflare/markdown/20-rocketflare-plugin-example-feature.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/shared](../../rocketflare/markdown/21-rocketflare-shared.md) · `dependencies` · `workspace:*`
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

This directory contains 114 tracked paths outside nested package directories. The index found declarations in 104. The following files have the most matches. Counts include fields and test helpers.

- `packages/kit-contracts/src/integrations.ts` · 181 matches
- `packages/kit-contracts/src/registry/agents.ts` · 112 matches
- `packages/kit-contracts/src/ai/knowledge-facts.ts` · 110 matches
- `packages/kit-contracts/src/ai/embeddings.ts` · 79 matches

## Read the implementation

Source `echo/packages/kit-contracts/src/mcp.ts:7`

```ts
import { z } from 'zod'
import type { Actions, Subjects } from './registry/permissions'

/** The two scopes a client may hold. A scope only narrows what the person may do; it never grants. */
```

Source `echo/packages/kit-contracts/src/mcp.ts:11`

```ts
export const MCP_SCOPES = ['mcp:read', 'mcp:write'] as const
export const mcpScopeSchema = z.enum(MCP_SCOPES)
export type McpScope = z.infer<typeof mcpScopeSchema>
```

Source `echo/packages/kit-contracts/src/mcp.ts:21`

```ts
export const MCP_TOOL_NAME_PATTERN = /^[A-Za-z0-9_-]{1,64}$/

/**
 * What the organisation exposes:
```

## Verification

Start with `packages/kit-contracts/tests/config/agent-interrupts.test.ts`, `packages/kit-contracts/tests/config/agent-run-committed.test.ts`, `packages/kit-contracts/tests/config/ahead-of-rollout.test.ts`, `packages/kit-contracts/tests/config/contracts-object.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@echo/cli` when changing `@rocketflare/kit-contracts`. A package test can pass while its caller still expects the earlier interface.

## Continue

[echo](00-overview.md) · [Local index](README.md) · [Next chapter](10-rocketflare-kit-core.md)
