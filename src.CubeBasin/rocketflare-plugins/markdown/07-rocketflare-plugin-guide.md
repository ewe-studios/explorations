# @rocketflare/plugin-guide

Provides the guide feature and its fixture configuration.

Source `rocketflare-plugins/plugins/guide/package.json:1`. This page covers `plugins/guide` at `032711337618`.

## Where the code lives

`plugins/guide/src/server.ts`, `plugins/guide/src/ui/index.ts`, `plugins/guide/src/testing/index.ts`, `plugins/guide/src/contracts/index.ts`, `plugins/guide/skills/guide/scripts/lib.mjs`, `plugins/guide/scaffold/apps/web/src/plugins/guide/server.ts`.

Selected declarations and module names in source order include `guideEngine`, `guideUiEngine`, `sha256`, `FIXTURE_CONFIG`, `FIXTURE_FILES`, `buildFixture`, `GUIDE_ID`, `GUIDE_API_ROOT`, `GUIDE_SYNC_JOB`, `GUIDE_PROMPT_KEY`, `GUIDE_CHAT_FEATURE`, `GUIDE_ANSWER_EVENT`, `GUIDE_SOURCES`, `GUIDE_META_SOURCE`, `GUIDE_META_EXTERNAL_ID`, `guideSourcesFor`.


```mermaid
flowchart TD
    N0["rocketflare-plugins source tree"] --> N1["plugins/guide"] --> N2["package.json"] --> N3["@rocketflare/plugin-guide"]
```

## Dependency boundary

Declared dependencies include `@rocketflare/kit-contracts`, `@rocketflare/kit-sdk`, `react-markdown`, `react-router-dom`, `rehype-raw`, `rehype-sanitize`, `remark-gfm`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/plugin-guide"] --> N1["@rocketflare/kit-contracts"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-contracts](../../echo/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](../../echo/markdown/10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](../../echo/markdown/16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](../../rocketflare/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](../../rocketflare/markdown/10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](../../rocketflare/markdown/16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 76 tracked paths outside nested package directories. The index found declarations in 44. The following files have the most matches. Counts include fields and test helpers.

- `plugins/guide/src/contracts/content.ts` · 116 matches
- `plugins/guide/src/contracts/index.ts` · 51 matches
- `plugins/guide/src/services/global-search.ts` · 28 matches
- `plugins/guide/src/ui/lib/conversation.ts` · 19 matches

## Read the implementation

Source `rocketflare-plugins/plugins/guide/src/server.ts:16`

```ts
import { toolCtx } from '@rocketflare/kit-sdk/ai'
import type { ServerPlugin } from '@rocketflare/kit-sdk/plugin-types'
import { guideViewFor } from './content'
import {
```

Source `rocketflare-plugins/plugins/guide/src/ui/index.ts:9`

```ts
import type { UiPlugin } from '@rocketflare/kit-sdk/ui-wiring'
import { lazy } from 'react'
import { guideShared } from '../contracts/index'
import { guideQueryKeys } from './query-keys'
```

Source `rocketflare-plugins/plugins/guide/src/testing/index.ts:8`

```ts
import { createHash } from 'node:crypto'
import { buildGuideBundle, type GuideBundle, type GuideSourceFile } from '../contracts/index'

export const sha256 = (text: string) => createHash('sha256').update(text, 'utf8').digest('hex')
```

## Verification

Start with `plugins/guide/scaffold/apps/web/src/plugins/guide/tests/api/routes/guide.test.ts`, `plugins/guide/scaffold/apps/web/src/plugins/guide/tests/config/generated.test.ts`, `plugins/guide/tests/config/content.test.ts`, `plugins/guide/tests/config/docs-stale.test.ts`.

Declared script names include `typecheck`.

**Integration check.** Resolve `@rocketflare/kit-contracts` in the environment that builds `@rocketflare/plugin-guide`. Record the version before comparing results across deployments.

## Continue

[rocketflare-plugins](00-overview.md) · [Local index](README.md) · [Next chapter](08-rocketflare-plugin-inbox.md)
