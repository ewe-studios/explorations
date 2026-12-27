# @rocketflare/kit-mcp

Builds the Model Context Protocol server context and handles tool results.

Source `rocketflare/packages/kit-mcp/package.json:1`. This page covers `packages/kit-mcp` at `9d7205085f79`.

## Where the code lives

`packages/kit-mcp/src/server.ts`, `packages/kit-mcp/src/cimd.ts`, `packages/kit-mcp/src/seal.ts`, `packages/kit-mcp/src/unit.ts`, `packages/kit-mcp/src/admin.ts`, `packages/kit-mcp/src/config.ts`.

Selected declarations and module names in source order include `McpServerContext`, `mcpInstructions`, `untrustedNotice`, `capResult`, `runMcpToolCall`, `buildMcpServer`, `CIMD_MAX_BYTES`, `CIMD_TIMEOUT_MS`, `CIMD_REFRESH_MS`, `CIMD_UNUSABLE`, `REDIRECT_NOT_REGISTERED`, `OAuthClientError`, `clientIdUrl`, `isLoopbackRedirect`, `cimdDocumentSchema`, `CimdDocument`.


```mermaid
flowchart TD
    N0["rocketflare source tree"] --> N1["packages/kit-mcp"] --> N2["package.json"] --> N3["@rocketflare/kit-mcp"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`, `@rocketflare/kit-integrations`.

Other manifests here that declare this name include `@rocketflare/web`, `@rocketflare/kit-testkit`.

Declared dependencies include `@modelcontextprotocol/server`, `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`, `@rocketflare/kit-integrations`, `hono-pino`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/web"] --> N1["@rocketflare/kit-mcp"] --> N2["@modelcontextprotocol/server"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-agents](../../echo/markdown/06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-ai](../../echo/markdown/07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-contracts](../../echo/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](../../echo/markdown/10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-integrations](../../echo/markdown/13-rocketflare-kit-integrations.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-platform-cloudflare](../../echo/markdown/15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](../../echo/markdown/17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/shared](../../echo/markdown/22-rocketflare-shared.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-integrations](13-rocketflare-kit-integrations.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-platform-cloudflare](15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/shared](21-rocketflare-shared.md) · `devDependencies` · `workspace:*`

### Manifests that reference this package

- [echo / @echo/web](../../echo/markdown/05-echo-web.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-agents](../../echo/markdown/06-rocketflare-kit-agents.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](../../echo/markdown/10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](../../echo/markdown/17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-tools](../../echo/markdown/18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-tools](18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/web](05-rocketflare-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 39 tracked paths outside nested package directories. The index found declarations in 33. The following files have the most matches. Counts include fields and test helpers.

- `packages/kit-mcp/src/authorization.ts` · 49 matches
- `packages/kit-mcp/src/internal/tokens.ts` · 26 matches
- `packages/kit-mcp/tests/api/security/mcp-visibility.test.ts` · 25 matches
- `packages/kit-mcp/src/server.ts` · 25 matches

## Read the implementation

Source `rocketflare/packages/kit-mcp/src/server.ts:14`

```ts
import { McpServer, type ScopeChallengeHandler } from '@modelcontextprotocol/server'
import { recordMcpToolCall } from '@rocketflare/kit-agents/governance/audit'
import { unitOfTool } from '@rocketflare/kit-ai/knowledge/tools'
import type { Tool } from '@rocketflare/kit-ai/tool-loop/agent-loop'
```

Source `rocketflare/packages/kit-mcp/src/server.ts:18`

```ts
import { mcpToolProfile, mcpWithoutApproval } from '@rocketflare/kit-ai/tool-loop/internal/surfaces'
import { ReadOnlyConnectionError } from '@rocketflare/kit-ai/tool-loop/internal/tool-person'
import {
  capUntrusted,
```

Source `rocketflare/packages/kit-mcp/src/server.ts:24`

```ts
import type { McpCallOutcome, McpPromptDef } from '@rocketflare/kit-contracts/mcp'
import { pgErrorCode } from '@rocketflare/kit-core/db/client'
import { READ_ONLY_VIOLATION } from '@rocketflare/kit-core/db/internal/read-only'
import { isApiError } from '@rocketflare/kit-core/http/errors'
```

## Verification

Start with `packages/kit-mcp/tests/api/mcp-admin-rules.test.ts`, `packages/kit-mcp/tests/api/mcp-oauth-admission.test.ts`, `packages/kit-mcp/tests/api/mcp-oauth.test.ts`, `packages/kit-mcp/tests/api/mcp-prompts.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@rocketflare/web` when changing `@rocketflare/kit-mcp`. A package test can pass while its caller still expects the earlier interface.

## Continue

[rocketflare](00-overview.md) · [Local index](README.md) · [Next chapter](15-rocketflare-kit-platform-cloudflare.md)
