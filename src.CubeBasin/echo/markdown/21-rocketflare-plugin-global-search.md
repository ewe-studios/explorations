# @rocketflare/plugin-global-search

Provides a common search surface across registered content. Scope results before showing snippets.

Source `echo/packages/plugin-global-search/package.json:1`. This page covers `packages/plugin-global-search` at `68a5dd9c3f3d`.

## Where the code lives

`packages/plugin-global-search/src/server.ts`, `packages/plugin-global-search/src/ui/index.ts`, `packages/plugin-global-search/src/schema/index.ts`, `packages/plugin-global-search/src/contracts/index.ts`, `packages/plugin-global-search/scaffold/apps/web/src/plugins/global-search/server.ts`, `packages/plugin-global-search/src/types.ts`.

Selected declarations and module names in source order include `globalSearchEngine`, `globalSearchUiEngine`, `GLOBAL_SEARCH_ID`, `SEARCH_PROVIDERS_EXTENSION`, `SEARCH_COMMANDS_EXTENSION`, `GLOBAL_SEARCH_CONFIG_SUBJECT`, `GLOBAL_SEARCH_SETTINGS_ENTITY`, `GLOBAL_SEARCH_RESULTS_ROOT`, `GLOBAL_SEARCH_PROVIDERS_ROOT`, `GLOBAL_SEARCH_RECENT_KEY`, `GLOBAL_SEARCH_PAGE_PATH`, `PROVIDER_TIMEOUT_MS`, `RRF_K`, `DENSE_ONLY_WEIGHT`, `RERANK_CANDIDATES`, `RERANK_TIMEOUT_MS`.


```mermaid
flowchart TD
    N0["echo source tree"] --> N1["packages/plugin-global-search"] --> N2["package.json"] --> N3["@rocketflare/plugin-global-search"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-contracts`, `@rocketflare/kit-sdk`.

Other manifests here that declare this name include `@echo/web`, `@rocketflare/shared`.

Declared dependencies include `@rocketflare/kit-contracts`, `@rocketflare/kit-sdk`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@echo/web"] --> N1["@rocketflare/plugin-global-search"] --> N2["@rocketflare/kit-contracts"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](../../rocketflare/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](../../rocketflare/markdown/10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](../../rocketflare/markdown/16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`

### Manifests that reference this package

- [echo / @echo/web](05-echo-web.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/shared](22-rocketflare-shared.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 52 tracked paths outside nested package directories. The index found declarations in 41. The following files have the most matches. Counts include fields and test helpers.

- `packages/plugin-global-search/src/contracts/index.ts` · 108 matches
- `packages/plugin-global-search/src/services/rerank.ts` · 47 matches
- `packages/plugin-global-search/src/ui/searchModel.ts` · 45 matches
- `packages/plugin-global-search/src/services/search.ts` · 24 matches

## Read the implementation

Source `echo/packages/plugin-global-search/src/server.ts:15`

```ts
import type { ServerPlugin } from '@rocketflare/kit-sdk/plugin-types'
import {
  GLOBAL_SEARCH_CONFIG_SUBJECT,
  globalSearchShared,
```

Source `echo/packages/plugin-global-search/src/ui/index.ts:13`

```ts
import type { UiPlugin } from '@rocketflare/kit-sdk/ui-wiring'
import { lazy } from 'react'
import { globalSearchShared, SEARCH_COMMANDS_EXTENSION } from '../contracts/index'
import { KIT_COMMANDS } from './commands'
```

Source `echo/packages/plugin-global-search/src/contracts/index.ts:25`

```ts
import type { SharedPlugin } from '@rocketflare/kit-contracts/plugins/types'
import { z } from 'zod'

/** The plugin's id — and the namespace for every key below. */
```

## Verification

Start with `packages/plugin-global-search/scaffold/apps/web/src/plugins/global-search/tests/api/routes/global-search-order.test.ts`, `packages/plugin-global-search/scaffold/apps/web/src/plugins/global-search/tests/api/routes/global-search.test.ts`, `packages/plugin-global-search/scaffold/apps/web/src/plugins/global-search/tests/ui/routes/search-page.test.tsx`, `packages/plugin-global-search/scaffold/apps/web/src/plugins/global-search/tests/ui/routes/search-settings.test.tsx`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@echo/web` when changing `@rocketflare/plugin-global-search`. A package test can pass while its caller still expects the earlier interface.

## Continue

[echo](00-overview.md) · [Local index](README.md) · [Next chapter](22-rocketflare-shared.md)
