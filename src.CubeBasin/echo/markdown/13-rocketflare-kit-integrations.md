# @rocketflare/kit-integrations

Coordinates external service credentials and tool connections.

Source `echo/packages/kit-integrations/package.json:1`. This page covers `packages/kit-integrations` at `68a5dd9c3f3d`.

## Where the code lives

`packages/kit-integrations/src/client/app.ts`, `packages/kit-integrations/src/mcp.ts`, `packages/kit-integrations/src/home.ts`, `packages/kit-integrations/src/unit.ts`, `packages/kit-integrations/src/admin.ts`, `packages/kit-integrations/src/probe.ts`.

Selected declarations and module names in source order include `AppCredentials`, `appCredentials`, `McpServerRow`, `MCP_CLIENT_METADATA_PATH`, `MCP_API_KEY_FIELD`, `MCP_GRANT_ISSUER_FIELD`, `mcpInstance`, `policyOn`, `approvalOf`, `ensureMcpInstallation`, `mcpServersForOwnAccounts`, `toMcpServer`, `loadMcpServerFor`, `loadUsableMcpServer`, `getMcpPolicyAs`, `updateMcpPolicyAs`.


```mermaid
flowchart TD
    N0["echo source tree"] --> N1["packages/kit-integrations"] --> N2["package.json"] --> N3["@rocketflare/kit-integrations"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`.

Other manifests here that declare this name include `@echo/web`, `@rocketflare/kit-mcp`, `@rocketflare/kit-sdk`, `@rocketflare/kit-testkit`.

Declared dependencies include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@echo/web"] --> N1["@rocketflare/kit-integrations"] --> N2["@rocketflare/kit-agents"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-ai](07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-platform-cloudflare](15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/shared](22-rocketflare-shared.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](../../rocketflare/markdown/06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](../../rocketflare/markdown/07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](../../rocketflare/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](../../rocketflare/markdown/10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-platform-cloudflare](../../rocketflare/markdown/15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/shared](../../rocketflare/markdown/21-rocketflare-shared.md) · `devDependencies` · `workspace:*`

### Manifests that reference this package

- [echo / @echo/web](05-echo-web.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-mcp](14-rocketflare-kit-mcp.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-mcp](../../rocketflare/markdown/14-rocketflare-kit-mcp.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](../../rocketflare/markdown/16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/web](../../rocketflare/markdown/05-rocketflare-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 127 tracked paths outside nested package directories. The index found declarations in 120. The following files have the most matches. Counts include fields and test helpers.

- `packages/kit-integrations/src/define.ts` · 166 matches
- `packages/kit-integrations/src/client/mcp-transport.ts` · 70 matches
- `packages/kit-integrations/src/mcp.ts` · 54 matches
- `packages/kit-integrations/src/webhooks-receive.ts` · 42 matches

## Read the implementation

Source `echo/packages/kit-integrations/src/client/app.ts:7`

```ts
import { openSecret } from '@rocketflare/kit-core/identity/providers/internal/keyring'
import type { OAuth2Auth } from '../define'
import { ownAppSecretAad } from '../internal/credentials'
import type { integrationInstallations } from '../schema'
```

Source `echo/packages/kit-integrations/src/mcp.ts:32`

```ts
import { ERROR_CODES } from '@rocketflare/kit-contracts/errors'
import {
  type AddIntegrationMcpServerRequest,
  addIntegrationMcpServerRequestSchema,
```

Source `echo/packages/kit-integrations/src/client/app.ts:11`

```ts
import { IntegrationError } from './errors'

type InstallationRow = typeof integrationInstallations.$inferSelect
```

## Verification

Start with `packages/kit-integrations/tests/api/integrations-acting.test.ts`, `packages/kit-integrations/tests/api/integrations-base-url.test.ts`, `packages/kit-integrations/tests/api/integrations-client-credentials.test.ts`, `packages/kit-integrations/tests/api/integrations-client.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@echo/web` when changing `@rocketflare/kit-integrations`. A package test can pass while its caller still expects the earlier interface.

## Continue

[echo](00-overview.md) · [Local index](README.md) · [Next chapter](14-rocketflare-kit-mcp.md)
