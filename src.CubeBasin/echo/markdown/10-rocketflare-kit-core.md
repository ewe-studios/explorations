# @rocketflare/kit-core

Collects the common provider, authorization and job infrastructure for the host.

Source `echo/packages/kit-core/package.json:1`. This page covers `packages/kit-core` at `68a5dd9c3f3d`.

## Where the code lives

`packages/kit-core/src/identity/providers/index.ts`, `packages/kit-core/src/permissions/internal/index.ts`, `packages/kit-core/src/unit.ts`, `packages/kit-core/src/config.ts`, `packages/kit-core/src/schema.ts`, `packages/kit-core/src/relations.ts`.

Selected declarations and module names in source order include `getProvider`, `configuredProviders`, `scopesOf`, `KitCoreJobType`, `createKitCoreUnit`, `LOG_LEVELS`, `CoreConfigDefaults`, `coreConfig`, `CoreConfig`, `AppEnvName`, `OAuthProviderName`, `orgWordsOf`, `isProduction`, `isDevelopment`, `oauthRedirectUri`, `hasEmail`.


```mermaid
flowchart TD
    N0["echo source tree"] --> N1["packages/kit-core"] --> N2["package.json"] --> N3["@rocketflare/kit-core"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-contracts`.

Other manifests here that declare this name include `@echo/evals`, `@echo/web`, `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-evals`, `@rocketflare/kit-examples`, `@rocketflare/kit-integrations`, `@rocketflare/kit-mcp`, `@rocketflare/kit-platform-cloudflare`, `@rocketflare/kit-sdk`, `@rocketflare/kit-testkit`, `@rocketflare/kit-tools`.

Declared dependencies include `@hono/zod-validator`, `@rocketflare/kit-contracts`, `hono-pino`, `jose`, `openid-client`, `pino`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@echo/evals"] --> N1["@rocketflare/kit-core"] --> N2["@hono/zod-validator"]
```

## Read the implementation

Source `echo/packages/kit-core/src/identity/providers/index.ts:5`

```ts
import {
  type OAuthProviderName,
  oauthProviderNameSchema,
} from '@rocketflare/kit-contracts/identity/auth'
```

Source `echo/packages/kit-core/src/permissions/internal/index.ts:1`

```ts
export type {
  Actions,
  AppAbility,
  EffectiveRole,
```

Source `echo/packages/kit-core/src/identity/providers/index.ts:9`

```ts
import type { CoreConfig } from '../../config'
import { isOidcOnly } from '../../config'
import { googleProvider } from './google'
import { microsoftProvider } from './microsoft'
```

## Verification

Start with `packages/kit-core/tests/api/__pins__/role-rules-authority.json`, `packages/kit-core/tests/api/__pins__/role-rules-principals.json`, `packages/kit-core/tests/api/__pins__/role-rules-reads.json`, `packages/kit-core/tests/api/access-requests.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@echo/evals` when changing `@rocketflare/kit-core`. A package test can pass while its caller still expects the earlier interface.

## Continue

[echo](00-overview.md) · [Local index](README.md) · [Next chapter](11-rocketflare-kit-evals.md)
