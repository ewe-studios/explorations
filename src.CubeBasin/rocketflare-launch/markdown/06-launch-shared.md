# @launch/shared

Private shared contracts for the Launch kit: zod schemas, error envelope, pagination, permission types. Consumed as TypeScript source by apps/web (API + UI) and apps/cli via the workspace link — no build step.

Source `rocketflare-launch/packages/shared/package.json:1`. This page covers `packages/shared` at `64f8d882090a`.

## Where the code lives

`packages/shared/src/index.ts`, `packages/shared/src/ai/index.ts`, `packages/shared/src/plugins/index.ts`, `packages/shared/src/plugins/analytics/index.ts`, `packages/shared/src/auth.ts`, `packages/shared/src/jobs.ts`.

Selected declarations and module names in source order include `SHARED_PLUGINS`, `sharedPlugins`, `ANALYTICS_PLUGIN_ID`, `ANALYTICS_DASHBOARDS_ENTITY`, `DASHBOARD_SUBJECT`, `ANALYTICS_SUBJECT`, `ANALYTICS_REFRESH_FACTS_JOB`, `analyticsRefreshFactsPayloadSchema`, `AnalyticsRefreshFactsPayload`, `analyticsRefreshFactsResponseSchema`, `AnalyticsRefreshFactsResponse`, `analyticsShared`.


```mermaid
flowchart TD
    N0["rocketflare-launch source tree"] --> N1["packages/shared"] --> N2["package.json"] --> N3["@launch/shared"]
```

## Dependency boundary

Other manifests here that declare this name include `@launch/cli`, `@launch/evals`, `@launch/web`.

Declared dependencies include `@ag-ui/core`, `@casl/ability`, `zod`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@launch/cli"] --> N1["@launch/shared"] --> N2["@ag-ui/core"]
```

## Read the implementation

Source `rocketflare-launch/packages/shared/src/index.ts:1`

```ts
export * from './access-requests'
export * from './activity'
export * from './admin'
export * from './ai'
```

Source `rocketflare-launch/packages/shared/src/ai/index.ts:2`

```ts
export * from './agent-models'
export * from './agents'
export * from './agui'
export * from './artifacts'
```

Source `rocketflare-launch/packages/shared/src/plugins/index.ts:13`

```ts
import { analyticsShared } from './analytics/index'
import type { SharedPlugin } from './types'

export const SHARED_PLUGINS = [analyticsShared] as const satisfies readonly SharedPlugin[]
```

## Verification

Declared script names include `typecheck`, `test`, `build`, `clean`.

**Change impact.** Check the contract in `@launch/cli` when changing `@launch/shared`. A package test can pass while its caller still expects the earlier interface.

## Continue

[rocketflare-launch](00-overview.md) · [Local index](README.md) · [Next chapter](07-s6-rp.md)
