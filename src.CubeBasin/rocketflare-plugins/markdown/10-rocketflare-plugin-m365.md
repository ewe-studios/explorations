# @rocketflare/plugin-m365

Declares Microsoft 365 integration roles and server behavior.

Source `rocketflare-plugins/plugins/m365/package.json:1`. This page covers `plugins/m365` at `032711337618`.

## Where the code lives

`plugins/m365/src/server.ts`, `plugins/m365/src/contracts/index.ts`, `plugins/m365/src/graph.ts`, `plugins/m365/src/provider.ts`, `plugins/m365/src/integration.ts`, `plugins/m365/src/notifications.ts`.

Selected declarations and module names in source order include `m365Server`, `M365_ID`, `M365_REQUIRED_ROLES`, `m365Shared`, `FetchLike`, `ConsentError`, `GRAPH_ORIGIN`, `LOGIN_ORIGIN`, `GRAPH_DEFAULT_SCOPE`, `graphUrl`, `GraphAccess`, `graphGet`, `exchangeCodeForIdToken`, `verifyConsentIdToken`, `tokenRoles`.


```mermaid
flowchart TD
    N0["rocketflare-plugins source tree"] --> N1["plugins/m365"] --> N2["package.json"] --> N3["@rocketflare/plugin-m365"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/plugin-connectors`.

Declared dependencies include `@rocketflare/kit-contracts`, `@rocketflare/kit-sdk`, `@rocketflare/plugin-connectors`, `jose`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/plugin-m365"] --> N1["@rocketflare/kit-contracts"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-contracts](../../echo/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](../../echo/markdown/10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](../../echo/markdown/16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](../../echo/markdown/17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](../../rocketflare/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](../../rocketflare/markdown/10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](../../rocketflare/markdown/16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-connectors](04-rocketflare-plugin-connectors.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 41 tracked paths outside nested package directories. The index found declarations in 10. The following files have the most matches. Counts include fields and test helpers.

- `plugins/m365/src/provider.ts` · 49 matches
- `plugins/m365/src/notifications.ts` · 28 matches
- `plugins/m365/tests/api/m365-notifications.test.ts` · 26 matches
- `plugins/m365/tests/entra-fixture.ts` · 22 matches

## Read the implementation

Source `rocketflare-plugins/plugins/m365/src/server.ts:12`

```ts
import { type EventHandler, eventCtx } from '@rocketflare/kit-sdk/emit'
import type { ServerPlugin } from '@rocketflare/kit-sdk/plugin-types'
import { connectorExtensions, requestSync } from '@rocketflare/plugin-connectors/server'
import { m365Shared } from './contracts/index'
```

Source `rocketflare-plugins/plugins/m365/src/contracts/index.ts:19`

```ts
import type { SharedPlugin } from '@rocketflare/kit-contracts/plugins/types'
import { z } from 'zod'

export const M365_ID = 'm365'
```

Source `rocketflare-plugins/plugins/m365/src/graph.ts:21`

```ts
import type { IntegrationClient } from '@rocketflare/kit-sdk/integrations'
import { IntegrationError } from '@rocketflare/kit-sdk/integrations'
import {
  ConnectorAuthError,
```

## Verification

Start with `plugins/m365/tests/api/m365-notifications.test.ts`, `plugins/m365/tests/api/m365.test.ts`, `plugins/m365/tests/config/provider.test.ts`, `plugins/m365/tests/entra-fixture.ts`.

Declared script names include `typecheck`.

**Integration check.** Resolve `@rocketflare/kit-contracts` in the environment that builds `@rocketflare/plugin-m365`. Record the version before comparing results across deployments.

## Continue

[rocketflare-plugins](00-overview.md) · [Local index](README.md) · [Next chapter](11-rocketflare-plugin-web-knowledge.md)
