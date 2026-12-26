# @rocketflare/plugin-connectors

Connects external sources to the host through plugin interfaces.

Source `rocketflare-plugins/plugins/connectors/package.json:1`. This page covers `plugins/connectors` at `032711337618`.

## Where the code lives

`plugins/connectors/src/server.ts`, `plugins/connectors/src/ui/index.ts`, `plugins/connectors/src/schema/index.ts`, `plugins/connectors/src/contracts/index.ts`, `plugins/connectors/scaffold/apps/cli/src/plugins/connectors/index.ts`, `plugins/connectors/scaffold/apps/web/src/plugins/connectors/server.ts`.

Selected declarations and module names in source order include `connectorsEngine`, `connectorsUiEngine`, `CONNECTORS_ID`, `CONNECTORS_FLAG`, `CONNECTOR_SUBJECT`, `CONNECTORS_SYNC_JOB`, `CONNECTOR_EXTENSION_KEYS`, `connectorExtensions`, `CONNECTORS_CONNECTIONS_ENTITY`, `CONNECTORS_EVENTS_ENTITY`, `CONNECTOR_RESOURCES`, `connectorResourceSchema`, `ConnectorResource`, `connectorProviderIdSchema`, `syncCursorStatusSchema`, `SyncCursorStatus`.


```mermaid
flowchart TD
    N0["rocketflare-plugins source tree"] --> N1["plugins/connectors"] --> N2["package.json"] --> N3["@rocketflare/plugin-connectors"]
```

## Dependency boundary

Other manifests here that declare this name include `@rocketflare/plugin-m365`.

Declared dependencies include `@rocketflare/kit-contracts`, `@rocketflare/kit-sdk`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/plugin-m365"] --> N1["@rocketflare/plugin-connectors"] --> N2["@rocketflare/kit-contracts"]
```

## Read the implementation

Source `rocketflare-plugins/plugins/connectors/src/server.ts:16`

```ts
import type { ServerPlugin } from '@rocketflare/kit-sdk/plugin-types'
import { CONNECTOR_SUBJECT, CONNECTORS_SYNC_JOB, connectorsShared } from './contracts/index'
import { handleConnectorsSync } from './jobs/sync'
import { CONNECTORS_CRON, enqueueDueSyncsTask } from './services/scheduled'
```

Source `rocketflare-plugins/plugins/connectors/src/ui/index.ts:12`

```ts
import type { UiPlugin } from '@rocketflare/kit-sdk/ui-wiring'
import { connectorsShared } from '../contracts/index'
import { connectorsQueryKeys } from './query-keys'
```

Source `rocketflare-plugins/plugins/connectors/src/schema/index.ts:5`

```ts
export * from './calendar-events'
export * from './directory'
export * from './legacy'
export * from './sync-cursors'
```

## Verification

Start with `plugins/connectors/scaffold/apps/web/src/plugins/connectors/tests/api/routes/connectors-order.test.ts`, `plugins/connectors/scaffold/apps/web/src/plugins/connectors/tests/api/routes/connectors.test.ts`, `plugins/connectors/scaffold/apps/web/src/plugins/connectors/tests/ui/routes/connections-redirect.test.tsx`, `plugins/connectors/tests/api/connectors.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@rocketflare/plugin-m365` when changing `@rocketflare/plugin-connectors`. A package test can pass while its caller still expects the earlier interface.

## Continue

[rocketflare-plugins](00-overview.md) · [Local index](README.md) · [Next chapter](05-rocketflare-plugin-freeagent.md)
