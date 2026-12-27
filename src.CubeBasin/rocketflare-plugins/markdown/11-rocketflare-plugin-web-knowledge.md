# @rocketflare/plugin-web-knowledge

Contributes web knowledge to the application. Keep source provenance when measuring retrieval.

Source `rocketflare-plugins/plugins/web-knowledge/package.json:1`. This page covers `plugins/web-knowledge` at `032711337618`.

## Where the code lives

`plugins/web-knowledge/src/server.ts`, `plugins/web-knowledge/src/ui/index.ts`, `plugins/web-knowledge/src/schema/index.ts`, `plugins/web-knowledge/src/contracts/index.ts`, `plugins/web-knowledge/src/services/providers/index.ts`, `plugins/web-knowledge/scaffold/apps/cli/src/plugins/web-knowledge/index.ts`.

Selected declarations and module names in source order include `webKnowledgeEngine`, `webKnowledgeUiEngine`, `WEB_KNOWLEDGE_ID`, `WEB_SEARCH_CONFIG_SUBJECT`, `WEB_SEARCH_SETTINGS_ENTITY`, `WEB_SEARCH_PROVIDERS`, `webSearchProviderSchema`, `WebSearchProvider`, `WebSearchProviderInfo`, `WEB_SEARCH_PROVIDER_INFO`, `WEB_SEARCH_MAX_RESULTS`, `WEB_SEARCH_DEFAULT_RESULTS`, `webSearchSettingsSchema`, `WebSearchSettings`, `updateWebSearchSettingsSchema`, `UpdateWebSearchSettings`.


```mermaid
flowchart TD
    N0["rocketflare-plugins source tree"] --> N1["plugins/web-knowledge"] --> N2["package.json"] --> N3["@rocketflare/plugin-web-knowledge"]
```

## Dependency boundary

Declared dependencies include `@rocketflare/kit-contracts`, `@rocketflare/kit-sdk`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/plugin-web-knowledge"] --> N1["@rocketflare/kit-contracts"]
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

This directory contains 71 tracked paths outside nested package directories. The index found declarations in 30. The following files have the most matches. Counts include fields and test helpers.

- `plugins/web-knowledge/src/services/providers/types.ts` · 26 matches
- `plugins/web-knowledge/src/contracts/index.ts` · 25 matches
- `plugins/web-knowledge/src/services/fetch-page.ts` · 23 matches
- `plugins/web-knowledge/src/services/settings.ts` · 18 matches

## Read the implementation

Source `rocketflare-plugins/plugins/web-knowledge/src/server.ts:14`

```ts
import { toolCtx } from '@rocketflare/kit-sdk/ai'
import type { ServerPlugin } from '@rocketflare/kit-sdk/plugin-types'
import { WEB_SEARCH_CONFIG_SUBJECT, webKnowledgeShared } from './contracts/index'
import { loadEnabledSearch } from './services/settings'
```

Source `rocketflare-plugins/plugins/web-knowledge/src/ui/index.ts:8`

```ts
import type { UiPlugin } from '@rocketflare/kit-sdk/ui-wiring'
import { webKnowledgeShared } from '../contracts/index'
import { webKnowledgeQueryKeys } from './query-keys'
```

Source `rocketflare-plugins/plugins/web-knowledge/src/contracts/index.ts:17`

```ts
import type { SharedPlugin } from '@rocketflare/kit-contracts/plugins/types'
import { z } from 'zod'

/** The plugin's id — and the namespace for every key below. */
```

## Verification

Start with `plugins/web-knowledge/scaffold/apps/web/src/plugins/web-knowledge/tests/api/routes/web-knowledge-order.test.ts`, `plugins/web-knowledge/scaffold/apps/web/src/plugins/web-knowledge/tests/api/routes/web-knowledge.test.ts`, `plugins/web-knowledge/scaffold/apps/web/src/plugins/web-knowledge/tests/ui/routes/web-search-settings.test.tsx`, `plugins/web-knowledge/tests/api/web-knowledge.test.ts`.

Declared script names include `typecheck`.

**Integration check.** Resolve `@rocketflare/kit-contracts` in the environment that builds `@rocketflare/plugin-web-knowledge`. Record the version before comparing results across deployments.

## Continue

[rocketflare-plugins](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
