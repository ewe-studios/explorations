# @rocketflare/plugin-global-search

Provides a common search surface across registered content. Scope results before showing snippets.

Source `rocketflare-plugins/plugins/global-search/package.json:1`. This page covers `plugins/global-search` at `032711337618`.

## Where the code lives

`plugins/global-search/src/server.ts`, `plugins/global-search/src/ui/index.ts`, `plugins/global-search/src/schema/index.ts`, `plugins/global-search/src/contracts/index.ts`, `plugins/global-search/scaffold/apps/web/src/plugins/global-search/server.ts`, `plugins/global-search/src/types.ts`.

Selected declarations and module names in source order include `globalSearchEngine`, `globalSearchUiEngine`, `GLOBAL_SEARCH_ID`, `SEARCH_PROVIDERS_EXTENSION`, `SEARCH_COMMANDS_EXTENSION`, `GLOBAL_SEARCH_CONFIG_SUBJECT`, `GLOBAL_SEARCH_SETTINGS_ENTITY`, `GLOBAL_SEARCH_RESULTS_ROOT`, `GLOBAL_SEARCH_PROVIDERS_ROOT`, `GLOBAL_SEARCH_RECENT_KEY`, `GLOBAL_SEARCH_PAGE_PATH`, `PROVIDER_TIMEOUT_MS`, `RRF_K`, `DENSE_ONLY_WEIGHT`, `RERANK_CANDIDATES`, `RERANK_TIMEOUT_MS`.


```mermaid
flowchart TD
    N0["rocketflare-plugins source tree"] --> N1["plugins/global-search"] --> N2["package.json"] --> N3["@rocketflare/plugin-global-search"]
```

## Dependency boundary

Declared dependencies include `@rocketflare/kit-contracts`, `@rocketflare/kit-sdk`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/plugin-global-search"] --> N1["@rocketflare/kit-contracts"]
```

## Read the implementation

Source `rocketflare-plugins/plugins/global-search/src/server.ts:15`

```ts
import type { ServerPlugin } from '@rocketflare/kit-sdk/plugin-types'
import {
  GLOBAL_SEARCH_CONFIG_SUBJECT,
  globalSearchShared,
```

Source `rocketflare-plugins/plugins/global-search/src/ui/index.ts:13`

```ts
import type { UiPlugin } from '@rocketflare/kit-sdk/ui-wiring'
import { lazy } from 'react'
import { globalSearchShared, SEARCH_COMMANDS_EXTENSION } from '../contracts/index'
import { KIT_COMMANDS } from './commands'
```

Source `rocketflare-plugins/plugins/global-search/src/contracts/index.ts:25`

```ts
import type { SharedPlugin } from '@rocketflare/kit-contracts/plugins/types'
import { z } from 'zod'

/** The plugin's id — and the namespace for every key below. */
```

## Verification

Start with `plugins/global-search/scaffold/apps/web/src/plugins/global-search/tests/api/routes/global-search-order.test.ts`, `plugins/global-search/scaffold/apps/web/src/plugins/global-search/tests/api/routes/global-search.test.ts`, `plugins/global-search/scaffold/apps/web/src/plugins/global-search/tests/ui/routes/search-page.test.tsx`, `plugins/global-search/scaffold/apps/web/src/plugins/global-search/tests/ui/routes/search-settings.test.tsx`.

Declared script names include `typecheck`.

**Integration check.** Resolve `@rocketflare/kit-contracts` in the environment that builds `@rocketflare/plugin-global-search`. Record the version before comparing results across deployments.

## Continue

[rocketflare-plugins](00-overview.md) · [Local index](README.md) · [Next chapter](07-rocketflare-plugin-guide.md)
