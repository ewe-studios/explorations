# @rocketflare/shared

Private shared contracts: zod schemas, error envelope, pagination, permission types. Consumed as TypeScript source by apps/web (API + UI) and apps/cli via the workspace link — no build step.

Source `rocketflare/packages/shared/package.json:1`. This page covers `packages/shared` at `9d7205085f79`.

## Where the code lives

`packages/shared/src/app.ts`, `packages/shared/src/plugins/index.ts`, `packages/shared/src/jobs.ts`, `packages/shared/src/units.ts`, `packages/shared/src/features.ts`, `packages/shared/src/realtime.ts`.

Selected declarations and module names in source order include `SHARED_DOMAINS`, `sharedDomains`, `SHARED_PLUGINS`, `sharedPlugins`, `JobInput`, `JobEnvelope`, `JobType`, `SHARED_UNITS`, `sharedUnits`, `sharedDomainIds`, `CONTRACT_UNITS`, `APP_ROLES`, `contracts`.


```mermaid
flowchart TD
    N0["rocketflare source tree"] --> N1["packages/shared"] --> N2["package.json"] --> N3["@rocketflare/shared"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-contracts`, `@rocketflare/plugin-example-feature`.

Other manifests here that declare this name include `@rocketflare/cli`, `@rocketflare/evals`, `@rocketflare/web`.

Declared dependencies include `@ag-ui/core`, `@casl/ability`, `@rocketflare/kit-contracts`, `@rocketflare/plugin-example-feature`, `zod`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/cli"] --> N1["@rocketflare/shared"] --> N2["@ag-ui/core"]
```

## Read the implementation

Source `rocketflare/packages/shared/src/app.ts:19`

```ts
import type { SharedDomain } from '@rocketflare/kit-contracts/plugins/types'

export const SHARED_DOMAINS = [] as const satisfies readonly SharedDomain[]
```

Source `rocketflare/packages/shared/src/plugins/index.ts:14`

```ts
import type { SharedPlugin } from '@rocketflare/kit-contracts/plugins/types'
import { exampleFeatureShared } from '@rocketflare/plugin-example-feature/contracts'

export const SHARED_PLUGINS = [exampleFeatureShared] as const satisfies readonly SharedPlugin[]
```

Source `rocketflare/packages/shared/src/jobs.ts:14`

```ts
import type { JobEnvelopeFrom, JobInputFrom } from '@rocketflare/kit-contracts/registry/jobs'
import { type CONTRACT_UNITS, contracts } from './units'

export {
```

## Verification

Declared script names include `typecheck`, `test`, `build`, `clean`.

**Change impact.** Check the contract in `@rocketflare/cli` when changing `@rocketflare/shared`. A package test can pass while its caller still expects the earlier interface.

## Continue

[rocketflare](00-overview.md) · [Local index](README.md) · [Next chapter](02-rocketflare.md)
