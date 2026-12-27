# @rocketflare/plugin-analytics

Supplies the cube service, dashboard definitions and test contracts. A host installs the plugin code and supplies the current tenant.

Source `rocketflare-plugins/plugins/analytics/package.json:1`. This page covers `plugins/analytics` at `032711337618`.

## Where the code lives

`plugins/analytics/src/server.ts`, `plugins/analytics/src/ui/index.ts`, `plugins/analytics/src/cubes/index.ts`, `plugins/analytics/src/schema/index.ts`, `plugins/analytics/src/contracts/index.ts`, `plugins/analytics/src/schema/facts/index.ts`.

Selected declarations and module names in source order include `analyticsEngine`, `analyticsUiEngine`, `ANALYTICS_CUBES`, `allCubes`, `cubesFor`, `ANALYTICS_PLUGIN_ID`, `ANALYTICS_DASHBOARDS_ENTITY`, `DASHBOARD_SUBJECT`, `ANALYTICS_SUBJECT`, `ANALYTICS_REFRESH_FACTS_JOB`, `analyticsRefreshFactsPayloadSchema`, `AnalyticsRefreshFactsPayload`, `analyticsRefreshFactsResponseSchema`, `AnalyticsRefreshFactsResponse`, `ANALYTICS_EXTENSION_KEYS`, `analyticsExtensions`.


```mermaid
flowchart TD
    N0["rocketflare-plugins source tree"] --> N1["plugins/analytics"] --> N2["package.json"] --> N3["@rocketflare/plugin-analytics"]
```

## Dependency boundary

Declared dependencies include `@rocketflare/kit-contracts`, `@rocketflare/kit-sdk`, `d3`, `drizzle-cube`, `react-grid-layout`, `react-is`, `recharts`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/plugin-analytics"] --> N1["@rocketflare/kit-contracts"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [drizzle-cube / drizzle-cube](../../drizzle-cube/markdown/02-drizzle-cube.md) · `dependencies` · `0.17.2`
- [echo / @rocketflare/kit-contracts](../../echo/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](../../echo/markdown/10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](../../echo/markdown/16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](../../echo/markdown/17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](../../rocketflare/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](../../rocketflare/markdown/10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](../../rocketflare/markdown/16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`

## Source coverage

This directory contains 152 tracked paths outside nested package directories. The index found declarations in 87. The following files have the most matches. Counts include fields and test helpers.

- `plugins/analytics/src/contracts/contracts.ts` · 33 matches
- `plugins/analytics/src/ui/hooks/useDashboardDateFilter.ts` · 25 matches
- `plugins/analytics/src/services/fact-tables/refresh.ts` · 22 matches
- `plugins/analytics/src/ui/hooks/useAnalyticsPages.ts` · 21 matches

## Read the implementation

Source `rocketflare-plugins/plugins/analytics/src/server.ts:27`

```ts
import { toolCtx } from '@rocketflare/kit-sdk/ai'
import type { ServerPlugin } from '@rocketflare/kit-sdk/plugin-types'
import { lazyHandler } from '@rocketflare/kit-sdk/units'
import {
```

Source `rocketflare-plugins/plugins/analytics/src/ui/index.ts:16`

```ts
import type { UiPlugin } from '@rocketflare/kit-sdk/ui-wiring'
import { analyticsShared } from '../contracts/index'
import { analyticsQueryKeys } from './query-keys'
```

Source `rocketflare-plugins/plugins/analytics/src/cubes/index.ts:8`

```ts
import type { Cube } from 'drizzle-cube/server'
import { contributedCubes, type UnitsCtx } from '../extensions'
import { activityEventsCube } from './activity-events'
import { tenantActivityDailyCube } from './tenant-activity-daily'
```

## Verification

Start with `plugins/analytics/scaffold/apps/web/src/plugins/analytics/tests/api/routes/analytics-pages-order.test.ts`, `plugins/analytics/scaffold/apps/web/src/plugins/analytics/tests/api/routes/analytics-pages.test.ts`, `plugins/analytics/scaffold/apps/web/src/plugins/analytics/tests/api/routes/assembly.test.ts`, `plugins/analytics/scaffold/apps/web/src/plugins/analytics/tests/api/routes/dashboard-visibility.test.ts`.

Declared script names include `typecheck`.

**Integration check.** Resolve `@rocketflare/kit-contracts` in the environment that builds `@rocketflare/plugin-analytics`. Record the version before comparing results across deployments.

## Continue

[Follow this integration across projects](../../markdown/11-contributions.md)

[rocketflare-plugins](00-overview.md) · [Local index](README.md) · [Next chapter](04-rocketflare-plugin-connectors.md)
