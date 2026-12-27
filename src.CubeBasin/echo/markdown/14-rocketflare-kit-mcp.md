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
- [echo / @rocketflare/shared](22-rocketflare-shared.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](../../rocketflare/markdown/06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](../../rocketflare/markdown/07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](../../rocketflare/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](../../rocketflare/markdown/10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-integrations](../../rocketflare/markdown/13-rocketflare-kit-integrations.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-platform-cloudflare](../../rocketflare/markdown/15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/shared](../../rocketflare/markdown/21-rocketflare-shared.md) · `devDependencies` · `workspace:*`

### Manifests that reference this package

- [echo / @echo/web](05-echo-web.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-tools](18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](../../rocketflare/markdown/06-rocketflare-kit-agents.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](../../rocketflare/markdown/10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-tools](../../rocketflare/markdown/18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/web](../../rocketflare/markdown/05-rocketflare-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 38 tracked paths outside nested package directories. The index found declarations in 32. The following files have the most matches. Counts include fields and test helpers.

- `packages/kit-mcp/src/authorization.ts` · 49 matches
- `packages/kit-mcp/src/internal/tokens.ts` · 26 matches
- `packages/kit-mcp/tests/api/security/mcp-visibility.test.ts` · 25 matches
- `packages/kit-mcp/src/server.ts` · 24 matches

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
