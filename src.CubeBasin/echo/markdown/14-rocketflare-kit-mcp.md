# @rocketflare/kit-mcp

Builds the Model Context Protocol server context and handles tool results.

Source `echo/packages/kit-mcp/package.json:1`. This page covers `packages/kit-mcp` at `68a5dd9c3f3d`.

## Where the code lives

`packages/kit-mcp/src/server.ts`, `packages/kit-mcp/src/cimd.ts`, `packages/kit-mcp/src/seal.ts`, `packages/kit-mcp/src/unit.ts`, `packages/kit-mcp/src/admin.ts`, `packages/kit-mcp/src/config.ts`.

Selected declarations and module names in source order include `McpServerContext`, `mcpInstructions`, `untrustedNotice`, `capResult`, `runMcpToolCall`, `buildMcpServer`, `CIMD_MAX_BYTES`, `CIMD_TIMEOUT_MS`, `CIMD_REFRESH_MS`, `CIMD_UNUSABLE`, `REDIRECT_NOT_REGISTERED`, `OAuthClientError`, `clientIdUrl`, `isLoopbackRedirect`, `cimdDocumentSchema`, `CimdDocument`.


```mermaid
flowchart TD
    N0["echo source tree"] --> N1["packages/kit-mcp"] --> N2["package.json"] --> N3["@rocketflare/kit-mcp"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`, `@rocketflare/kit-integrations`.

Other manifests here that declare this name include `@echo/web`, `@rocketflare/kit-testkit`.

Declared dependencies include `@modelcontextprotocol/server`, `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`, `@rocketflare/kit-integrations`, `hono-pino`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@echo/web"] --> N1["@rocketflare/kit-mcp"] --> N2["@modelcontextprotocol/server"]
```

## Read the implementation

Source `echo/packages/kit-mcp/src/server.ts:14`

```ts
import { McpServer, type ScopeChallengeHandler } from '@modelcontextprotocol/server'
import type { Tool } from '@rocketflare/kit-ai/tool-loop/agent-loop'
import { mcpToolProfile } from '@rocketflare/kit-ai/tool-loop/internal/surfaces'
import {
```

Source `echo/packages/kit-mcp/src/cimd.ts:20`

```ts
import { isPublicHostname } from '@rocketflare/kit-integrations/client/url-guard'
import { eq } from 'drizzle-orm'
import { z } from 'zod'
import type { McpDatabase } from './internal/database'
```

Source `echo/packages/kit-mcp/src/server.ts:21`

```ts
import type { McpCallOutcome, McpPromptDef } from '@rocketflare/kit-contracts/mcp'
import { isApiError } from '@rocketflare/kit-core/http/errors'
import type { Defer } from '@rocketflare/kit-core/http/route-helpers'
import type { Tracer } from '@rocketflare/kit-core/observability/internal/tracer'
```

## Verification

Start with `packages/kit-mcp/tests/api/mcp-admin-rules.test.ts`, `packages/kit-mcp/tests/api/mcp-oauth-admission.test.ts`, `packages/kit-mcp/tests/api/mcp-oauth.test.ts`, `packages/kit-mcp/tests/api/mcp-prompts.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@echo/web` when changing `@rocketflare/kit-mcp`. A package test can pass while its caller still expects the earlier interface.

## Continue

[echo](00-overview.md) · [Local index](README.md) · [Next chapter](15-rocketflare-kit-platform-cloudflare.md)
