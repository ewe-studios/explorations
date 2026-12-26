# @cliftonc/leo

SEO management CLI for Google Search Console

Source `leo/package.json:1`. This page covers `.` at `df566472a86e`.

## Where the code lives

`src/cli.ts`, `src/auth.ts`, `src/cache.ts`, `src/inspect.ts`, `src/sitemap.ts`, `src/indexing.ts`.

Selected declarations and module names in source order include `getAuthClient`, `getConfigDir`, `CachedUrl`, `DomainCache`, `loadCache`, `saveCache`, `updateCacheEntry`, `getUrlsToCheck`, `getCacheSummary`, `InspectionResult`, `inspectUrl`, `isIndexed`, `formatResult`.


```mermaid
flowchart TD
    N0["leo source tree"] --> N1["Root"] --> N2["package.json"] --> N3["@cliftonc/leo"]
```

## Dependency boundary

Declared dependencies include `chalk`, `commander`, `googleapis`, `ora`, `xml2js`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@cliftonc/leo"] --> N1["chalk"]
```

## Read the implementation

Source `leo/src/cli.ts:3`

```ts
import { Command } from 'commander'
import chalk from 'chalk'
import baseOra from 'ora'
import { getAuthClient, getConfigDir } from './auth.js'
```

Source `leo/src/auth.ts:1`

```ts
import { google } from 'googleapis'
import type { Auth } from 'googleapis'
import fs from 'node:fs'
import path from 'node:path'
```

Source `leo/src/cache.ts:1`

```ts
import fs from 'node:fs'
import path from 'node:path'

const CACHE_DIR = path.join(
```

## Verification

Declared script names include `build`, `prepublishOnly`, `dev`, `start`.

**Integration check.** Resolve `chalk` in the environment that builds `@cliftonc/leo`. Record the version before comparing results across deployments.

## Continue

[leo](00-overview.md) · [Local index](README.md) · [Next chapter](01-architecture.md)
