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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-ai](07-rocketflare-kit-ai.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-mcp](14-rocketflare-kit-mcp.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-platform-cloudflare](15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](16-rocketflare-kit-sdk.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-tools](18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/shared](22-rocketflare-shared.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](../../rocketflare/markdown/06-rocketflare-kit-agents.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](../../rocketflare/markdown/07-rocketflare-kit-ai.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](../../rocketflare/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-mcp](../../rocketflare/markdown/14-rocketflare-kit-mcp.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-platform-cloudflare](../../rocketflare/markdown/15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](../../rocketflare/markdown/16-rocketflare-kit-sdk.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-tools](../../rocketflare/markdown/18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/shared](../../rocketflare/markdown/21-rocketflare-shared.md) · `devDependencies` · `workspace:*`

### Manifests that reference this package

- [echo / @echo/evals](04-echo-evals.md) · `dependencies` · `workspace:*`
- [echo / @echo/web](05-echo-web.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-ai](07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-evals](11-rocketflare-kit-evals.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-examples](12-rocketflare-kit-examples.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-integrations](13-rocketflare-kit-integrations.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-mcp](14-rocketflare-kit-mcp.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-platform-cloudflare](15-rocketflare-kit-platform-cloudflare.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-tools](18-rocketflare-kit-tools.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/plugin-example-feature](20-rocketflare-plugin-example-feature.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/plugin-global-search](21-rocketflare-plugin-global-search.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/evals](../../rocketflare/markdown/04-rocketflare-evals.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](../../rocketflare/markdown/06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](../../rocketflare/markdown/07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-evals](../../rocketflare/markdown/11-rocketflare-kit-evals.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-examples](../../rocketflare/markdown/12-rocketflare-kit-examples.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-integrations](../../rocketflare/markdown/13-rocketflare-kit-integrations.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-mcp](../../rocketflare/markdown/14-rocketflare-kit-mcp.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-platform-cloudflare](../../rocketflare/markdown/15-rocketflare-kit-platform-cloudflare.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](../../rocketflare/markdown/16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-tools](../../rocketflare/markdown/18-rocketflare-kit-tools.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/plugin-example-feature](../../rocketflare/markdown/20-rocketflare-plugin-example-feature.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/web](../../rocketflare/markdown/05-rocketflare-web.md) · `dependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-analytics](../../rocketflare-plugins/markdown/03-rocketflare-plugin-analytics.md) · `devDependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-connectors](../../rocketflare-plugins/markdown/04-rocketflare-plugin-connectors.md) · `devDependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-freeagent](../../rocketflare-plugins/markdown/05-rocketflare-plugin-freeagent.md) · `devDependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-global-search](../../rocketflare-plugins/markdown/06-rocketflare-plugin-global-search.md) · `devDependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-guide](../../rocketflare-plugins/markdown/07-rocketflare-plugin-guide.md) · `devDependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-inbox](../../rocketflare-plugins/markdown/08-rocketflare-plugin-inbox.md) · `devDependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-issue-reports](../../rocketflare-plugins/markdown/09-rocketflare-plugin-issue-reports.md) · `devDependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-m365](../../rocketflare-plugins/markdown/10-rocketflare-plugin-m365.md) · `devDependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-web-knowledge](../../rocketflare-plugins/markdown/11-rocketflare-plugin-web-knowledge.md) · `devDependencies` · `workspace:*`

## Source coverage

This directory contains 391 tracked paths outside nested package directories. The index found declarations in 361. The following files have the most matches. Counts include fields and test helpers.

- `packages/kit-core/src/platform/types.ts` · 168 matches
- `packages/kit-core/src/db/client.ts` · 88 matches
- `packages/kit-core/src/testing/internal/runs.ts` · 76 matches
- `packages/kit-core/src/observability/internal/tracer.ts` · 72 matches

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
