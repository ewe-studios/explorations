# @rocketflare/kit-contracts

Defines shared protocol schemas and permission scopes.

Source `rocketflare/packages/kit-contracts/package.json:1`. This page covers `packages/kit-contracts` at `9d7205085f79`.

## Where the code lives

`packages/kit-contracts/src/mcp.ts`, `packages/kit-contracts/src/home.ts`, `packages/kit-contracts/src/admin.ts`, `packages/kit-contracts/src/files.ts`, `packages/kit-contracts/src/oauth.ts`, `packages/kit-contracts/src/paths.ts`.

Selected declarations and module names in source order include `MCP_SCOPES`, `mcpScopeSchema`, `McpScope`, `MCP_TOOL_NAME_PATTERN`, `McpExposure`, `McpConnectPolicy`, `mcpSettingsSchema`, `McpSettings`, `mcpSettingsResponseSchema`, `McpSettingsResponse`, `updateMcpSettingsRequestSchema`, `UpdateMcpSettingsRequest`, `McpToolListing`, `mcpToolListResponseSchema`, `McpToolListResponse`, `McpCallOutcome`.


```mermaid
flowchart TD
    N0["rocketflare source tree"] --> N1["packages/kit-contracts"] --> N2["package.json"] --> N3["@rocketflare/kit-contracts"]
```

## Dependency boundary

Other manifests here that declare this name include `@rocketflare/cli`, `@rocketflare/evals`, `@rocketflare/web`, `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-cli`, `@rocketflare/kit-core`, `@rocketflare/kit-evals`, `@rocketflare/kit-examples`, `@rocketflare/kit-integrations`, `@rocketflare/kit-mcp`, `@rocketflare/kit-platform-cloudflare`, `@rocketflare/kit-sdk`, `@rocketflare/kit-testkit`, `@rocketflare/kit-tools`, `@rocketflare/kit-ui`, `@rocketflare/plugin-example-feature`, `@rocketflare/shared`.



```mermaid
flowchart TD
    N0["@rocketflare/cli"] --> N1["@rocketflare/kit-contracts"]
```

## Read the implementation

Source `rocketflare/packages/kit-contracts/src/mcp.ts:7`

```ts
import { z } from 'zod'
import type { Actions, Subjects } from './registry/permissions'

/** The two scopes a client may hold. A scope only narrows what the person may do; it never grants. */
```

Source `rocketflare/packages/kit-contracts/src/mcp.ts:11`

```ts
export const MCP_SCOPES = ['mcp:read', 'mcp:write'] as const
export const mcpScopeSchema = z.enum(MCP_SCOPES)
export type McpScope = z.infer<typeof mcpScopeSchema>
```

Source `rocketflare/packages/kit-contracts/src/mcp.ts:21`

```ts
export const MCP_TOOL_NAME_PATTERN = /^[A-Za-z0-9_-]{1,64}$/

/**
 * What the organisation exposes:
```

## Verification

Start with `packages/kit-contracts/tests/config/agent-interrupts.test.ts`, `packages/kit-contracts/tests/config/agent-run-committed.test.ts`, `packages/kit-contracts/tests/config/ahead-of-rollout.test.ts`, `packages/kit-contracts/tests/config/contracts-object.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@rocketflare/cli` when changing `@rocketflare/kit-contracts`. A package test can pass while its caller still expects the earlier interface.

## Continue

[rocketflare](00-overview.md) · [Local index](README.md) · [Next chapter](10-rocketflare-kit-core.md)
