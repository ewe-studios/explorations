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
