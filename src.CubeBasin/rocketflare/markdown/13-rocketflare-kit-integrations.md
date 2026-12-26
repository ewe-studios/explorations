# @rocketflare/kit-integrations

Coordinates external service credentials and tool connections.

Source `rocketflare/packages/kit-integrations/package.json:1`. This page covers `packages/kit-integrations` at `9d7205085f79`.

## Where the code lives

`packages/kit-integrations/src/client/app.ts`, `packages/kit-integrations/src/mcp.ts`, `packages/kit-integrations/src/home.ts`, `packages/kit-integrations/src/unit.ts`, `packages/kit-integrations/src/admin.ts`, `packages/kit-integrations/src/probe.ts`.

Selected declarations and module names in source order include `AppCredentials`, `appCredentials`, `McpServerRow`, `MCP_CLIENT_METADATA_PATH`, `MCP_API_KEY_FIELD`, `MCP_GRANT_ISSUER_FIELD`, `mcpInstance`, `policyOn`, `approvalOf`, `ensureMcpInstallation`, `mcpServersForOwnAccounts`, `toMcpServer`, `loadMcpServerFor`, `loadUsableMcpServer`, `getMcpPolicyAs`, `updateMcpPolicyAs`.


```mermaid
flowchart TD
    N0["rocketflare source tree"] --> N1["packages/kit-integrations"] --> N2["package.json"] --> N3["@rocketflare/kit-integrations"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`.

Other manifests here that declare this name include `@rocketflare/web`, `@rocketflare/kit-mcp`, `@rocketflare/kit-sdk`, `@rocketflare/kit-testkit`.

Declared dependencies include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/web"] --> N1["@rocketflare/kit-integrations"] --> N2["@rocketflare/kit-agents"]
```

## Read the implementation

Source `rocketflare/packages/kit-integrations/src/client/app.ts:7`

```ts
import { openSecret } from '@rocketflare/kit-core/identity/providers/internal/keyring'
import type { OAuth2Auth } from '../define'
import { ownAppSecretAad } from '../internal/credentials'
import type { integrationInstallations } from '../schema'
```

Source `rocketflare/packages/kit-integrations/src/mcp.ts:32`

```ts
import { ERROR_CODES } from '@rocketflare/kit-contracts/errors'
import {
  type AddIntegrationMcpServerRequest,
  addIntegrationMcpServerRequestSchema,
```

Source `rocketflare/packages/kit-integrations/src/client/app.ts:11`

```ts
import { IntegrationError } from './errors'

type InstallationRow = typeof integrationInstallations.$inferSelect
```

## Verification

Start with `packages/kit-integrations/tests/api/integrations-acting.test.ts`, `packages/kit-integrations/tests/api/integrations-base-url.test.ts`, `packages/kit-integrations/tests/api/integrations-client-credentials.test.ts`, `packages/kit-integrations/tests/api/integrations-client.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@rocketflare/web` when changing `@rocketflare/kit-integrations`. A package test can pass while its caller still expects the earlier interface.

## Continue

[rocketflare](00-overview.md) · [Local index](README.md) · [Next chapter](14-rocketflare-kit-mcp.md)
