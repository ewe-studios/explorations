# @rocketflare/plugin-example-feature

Demonstrates how to register a feature across the host and its user interface.

Source `rocketflare/packages/plugin-example-feature/package.json:1`. This page covers `packages/plugin-example-feature` at `9d7205085f79`.

## Where the code lives

`packages/plugin-example-feature/src/server.ts`, `packages/plugin-example-feature/src/ui/index.ts`, `packages/plugin-example-feature/src/schema/index.ts`, `packages/plugin-example-feature/src/contracts/index.ts`, `packages/plugin-example-feature/scaffold/apps/cli/src/plugins/example-feature/index.ts`, `packages/plugin-example-feature/scaffold/apps/web/src/plugins/example-feature/server.ts`.

Selected declarations and module names in source order include `exampleFeatureEngine`, `exampleFeatureUiEngine`, `EXAMPLE_FEATURE_ID`, `EXAMPLE_FEATURE_FLAG`, `EXAMPLE_PING_JOB`, `EXAMPLE_NOTE_SUBJECT`, `EXAMPLE_NOTE_CREATED_EVENT`, `EXAMPLE_NOTE_STATS_AGENT`, `EXAMPLE_NOTE_STATS_PROMPT`, `EXAMPLE_NOTE_TITLE_MAX`, `EXAMPLE_NOTE_BODY_MAX`, `exampleNoteSchema`, `ExampleNote`, `exampleNoteListResponseSchema`, `ExampleNoteListResponse`, `exampleNoteListQuerySchema`.


```mermaid
flowchart TD
    N0["rocketflare source tree"] --> N1["packages/plugin-example-feature"] --> N2["package.json"] --> N3["@rocketflare/plugin-example-feature"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-contracts`, `@rocketflare/kit-sdk`.

Other manifests here that declare this name include `@rocketflare/cli`, `@rocketflare/web`, `@rocketflare/shared`.

Declared dependencies include `@rocketflare/kit-contracts`, `@rocketflare/kit-sdk`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/cli"] --> N1["@rocketflare/plugin-example-feature"] --> N2["@rocketflare/kit-contracts"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-contracts](../../echo/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](../../echo/markdown/10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](../../echo/markdown/16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](../../echo/markdown/17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`

### Manifests that reference this package

- [echo / @echo/cli](../../echo/markdown/03-echo-cli.md) · `dependencies` · `workspace:*`
- [echo / @echo/web](../../echo/markdown/05-echo-web.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/shared](../../echo/markdown/22-rocketflare-shared.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/cli](03-rocketflare-cli.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/shared](21-rocketflare-shared.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/web](05-rocketflare-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 44 tracked paths outside nested package directories. The index found declarations in 31. The following files have the most matches. Counts include fields and test helpers.

- `packages/plugin-example-feature/src/contracts/index.ts` · 31 matches
- `packages/plugin-example-feature/src/services/notes.ts` · 15 matches
- `packages/plugin-example-feature/scaffold/apps/web/src/plugins/example-feature/tests/api/routes/sso.test.ts` · 12 matches
- `packages/plugin-example-feature/scaffold/apps/web/src/plugins/example-feature/tests/api/routes/notes.test.ts` · 10 matches

## Read the implementation

Source `rocketflare/packages/plugin-example-feature/src/server.ts:19`

```ts
import { toolCtx } from '@rocketflare/kit-sdk/ai'
import type { ServerPlugin } from '@rocketflare/kit-sdk/plugin-types'
import { lazyHandler } from '@rocketflare/kit-sdk/units'
import { exampleNoteStatsAgent, exampleNoteStatsPrompt } from './agents/note-stats'
```

Source `rocketflare/packages/plugin-example-feature/src/ui/index.ts:18`

```ts
import type { UiPlugin } from '@rocketflare/kit-sdk/ui-wiring'
import { exampleFeatureShared } from '../contracts/index'
import { exampleFeatureQueryKeys } from './query-keys'
```

Source `rocketflare/packages/plugin-example-feature/src/contracts/index.ts:25`

```ts
import type { FeatureDefinition, SharedPlugin } from '@rocketflare/kit-contracts/plugins/api'
import { paginatedResponse, paginationQuerySchema } from '@rocketflare/kit-contracts/plugins/api'
import { z } from 'zod'
```

## Verification

Start with `packages/plugin-example-feature/scaffold/apps/web/src/plugins/example-feature/tests/api/routes/assembly.test.ts`, `packages/plugin-example-feature/scaffold/apps/web/src/plugins/example-feature/tests/api/routes/notes-order.test.ts`, `packages/plugin-example-feature/scaffold/apps/web/src/plugins/example-feature/tests/api/routes/notes.test.ts`, `packages/plugin-example-feature/scaffold/apps/web/src/plugins/example-feature/tests/api/routes/sso-required.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@rocketflare/cli` when changing `@rocketflare/plugin-example-feature`. A package test can pass while its caller still expects the earlier interface.

## Continue

[rocketflare](00-overview.md) · [Local index](README.md) · [Next chapter](21-rocketflare-shared.md)
