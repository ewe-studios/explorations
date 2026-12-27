# @rocketflare/plugin-freeagent

Contributes accounting cubes over a local mirror. Both category address and tenant identify a joined category.

Source `rocketflare-plugins/plugins/freeagent/package.json:1`. This page covers `plugins/freeagent` at `032711337618`.

## Where the code lives

`plugins/freeagent/src/server.ts`, `plugins/freeagent/src/ui/index.ts`, `plugins/freeagent/src/cubes/index.ts`, `plugins/freeagent/src/schema/index.ts`, `plugins/freeagent/src/testing/index.ts`, `plugins/freeagent/src/contracts/index.ts`.

Selected declarations and module names in source order include `freeagentEngine`, `freeagentUiEngine`, `CubeQueryContext`, `tenantOf`, `FreeAgentCube`, `freeagentCategoriesCube`, `freeagentTransactionsCube`, `freeagentExplanationsCube`, `freeagentInvoicesCube`, `freeagentBillsCube`, `FREEAGENT_CUBES`, `FREEAGENT_CUBE_ISOLATION_CASES`, `FREEAGENT_ANALYTICS_EXTENSIONS`.


```mermaid
flowchart TD
    N0["rocketflare-plugins source tree"] --> N1["plugins/freeagent"] --> N2["package.json"] --> N3["@rocketflare/plugin-freeagent"]
```

## Dependency boundary

Declared dependencies include `@rocketflare/kit-contracts`, `@rocketflare/kit-sdk`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/plugin-freeagent"] --> N1["@rocketflare/kit-contracts"]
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

## Source coverage

This directory contains 72 tracked paths outside nested package directories. The index found declarations in 41. The following files have the most matches. Counts include fields and test helpers.

- `plugins/freeagent/src/contracts/index.ts` · 51 matches
- `plugins/freeagent/src/services/mapping.ts` · 29 matches
- `plugins/freeagent/src/services/client.ts` · 29 matches
- `plugins/freeagent/src/cubes/index.ts` · 28 matches

## Read the implementation

Source `rocketflare-plugins/plugins/freeagent/src/server.ts:12`

```ts
import { toolCtx } from '@rocketflare/kit-sdk/ai'
import type { ServerPlugin } from '@rocketflare/kit-sdk/plugin-types'
import { freeagentHooksRouter } from './api/hooks'
import { FREEAGENT_SUBJECT, FREEAGENT_SYNC_JOB, freeagentShared } from './contracts/index'
```

Source `rocketflare-plugins/plugins/freeagent/src/ui/index.ts:7`

```ts
import type { UiPlugin } from '@rocketflare/kit-sdk/ui-wiring'
import { freeagentShared } from '../contracts/index'
import { freeagentQueryKeys } from './query-keys'
```

Source `rocketflare-plugins/plugins/freeagent/src/cubes/index.ts:19`

```ts
import type { Database } from '@rocketflare/kit-sdk/types'
import { eq, gt, lt, type SQL, sql } from 'drizzle-orm'
import {
  freeagentBankTransactions,
```

## Verification

Start with `plugins/freeagent/scaffold/apps/web/src/plugins/freeagent/tests/api/routes/freeagent-order.test.ts`, `plugins/freeagent/scaffold/apps/web/src/plugins/freeagent/tests/api/routes/freeagent.test.ts`, `plugins/freeagent/tests/api/cubes.test.ts`, `plugins/freeagent/tests/api/freeagent-fixtures.ts`.

Declared script names include `typecheck`.

**Integration check.** Resolve `@rocketflare/kit-contracts` in the environment that builds `@rocketflare/plugin-freeagent`. Record the version before comparing results across deployments.

## Continue

[Follow this integration across projects](../../markdown/11-contributions.md)

[rocketflare-plugins](00-overview.md) · [Local index](README.md) · [Next chapter](06-rocketflare-plugin-global-search.md)
