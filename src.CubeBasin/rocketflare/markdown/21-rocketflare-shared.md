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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-contracts](../../echo/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/plugin-example-feature](../../echo/markdown/20-rocketflare-plugin-example-feature.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/plugin-example-feature](20-rocketflare-plugin-example-feature.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [echo / @echo/cli](../../echo/markdown/03-echo-cli.md) · `dependencies` · `workspace:*`
- [echo / @echo/evals](../../echo/markdown/04-echo-evals.md) · `dependencies` · `workspace:*`
- [echo / @echo/web](../../echo/markdown/05-echo-web.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-agents](../../echo/markdown/06-rocketflare-kit-agents.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-ai](../../echo/markdown/07-rocketflare-kit-ai.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-cli](../../echo/markdown/08-rocketflare-kit-cli.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-contracts](../../echo/markdown/09-rocketflare-kit-contracts.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](../../echo/markdown/10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-integrations](../../echo/markdown/13-rocketflare-kit-integrations.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-mcp](../../echo/markdown/14-rocketflare-kit-mcp.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-platform-cloudflare](../../echo/markdown/15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](../../echo/markdown/16-rocketflare-kit-sdk.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-tools](../../echo/markdown/18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-ui](../../echo/markdown/19-rocketflare-kit-ui.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/cli](03-rocketflare-cli.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/evals](04-rocketflare-evals.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](07-rocketflare-kit-ai.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-cli](08-rocketflare-kit-cli.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-integrations](13-rocketflare-kit-integrations.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-mcp](14-rocketflare-kit-mcp.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-platform-cloudflare](15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](16-rocketflare-kit-sdk.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-tools](18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ui](19-rocketflare-kit-ui.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/web](05-rocketflare-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 15 tracked paths outside nested package directories. The index found declarations in 10. The following files have the most matches. Counts include fields and test helpers.

- `packages/shared/src/ai/agents.ts` · 16 matches
- `packages/shared/src/features.ts` · 7 matches
- `packages/shared/src/units.ts` · 6 matches
- `packages/shared/src/permissions.ts` · 6 matches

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

[rocketflare](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
