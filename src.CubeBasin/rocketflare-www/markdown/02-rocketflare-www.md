# rocketflare-www

The public site normalizes page addresses and proxies the repository star count. It illustrates why acquisition metrics need canonical page keys.

Source `rocketflare-www/package.json:1`. This page covers `.` at `9d6636c26c78`.

## Where the code lives

`worker/index.ts`, `astro.config.mjs`, `scripts/md-twins.mjs`, `scripts/sync-plugins.mjs`, `scripts/sync-releases.mjs`, `scripts/sync-security.mjs`.

Selected declarations and module names in source order include `movedRedirect`, `canonicalRedirect`, `rewriteLink`, `transform`, `inlineHtml`, `parseChangelog`, `GITHUB_URL`, `ROCKETPOD_GITHUB_URL`, `ROCKETPOD_VERSION`, `DRIZZLE_CUBE_URL`, `CONCEPTS_URL`, `SETUP_URL`, `ADAPTING_URL`, `DEPLOY_URL`, `CHANGELOG_URL`, `UPGRADES_URL`.


```mermaid
flowchart TD
    N0["rocketflare-www source tree"] --> N1["Root"] --> N2["package.json"] --> N3["rocketflare-www"]
```

## Dependency boundary

Declared dependencies include `@astrojs/sitemap`, `astro`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["rocketflare-www"] --> N1["@astrojs/sitemap"]
```

## Source coverage

This directory contains 311 tracked paths outside nested package directories. The index found declarations in 69. The following files have the most matches. Counts include fields and test helpers.

- `worker-configuration.d.ts` · 3921 matches
- `src/data/get-started.ts` · 63 matches
- `src/data/plugins.ts` · 51 matches
- `src/data/site.ts` · 49 matches

## Read the implementation

Source `rocketflare-www/worker/index.ts:26`

```ts
const REPO = 'rocketflare-dev/rocketflare'
const CACHE_SECONDS = 3600

/** The one host this site answers on; everything else redirects to it. */
```

Source `rocketflare-www/astro.config.mjs:2`

```mjs
import { defineConfig, fontProviders } from 'astro/config'
import sitemap from '@astrojs/sitemap'
import { SITEMAP_EXCLUDED_PATHS } from './src/data/pages'
import { lastmodFor } from './src/data/lastmod'
```

Source `rocketflare-www/scripts/md-twins.mjs:19`

```mjs
import { readFile, writeFile, mkdir } from 'node:fs/promises'
import { existsSync } from 'node:fs'
import path from 'node:path'
```

## Verification

Declared script names include `dev`, `build`, `preview`, `astro`, `deploy`, `typecheck:worker`, `types`, `sync:releases`, `check:releases`, `sync:plugins`, `check:plugins`, `sync:security`.

**Integration check.** Resolve `@astrojs/sitemap` in the environment that builds `rocketflare-www`. Record the version before comparing results across deployments.

## Continue

[rocketflare-www](00-overview.md) · [Local index](README.md) · [Next chapter](03-rocketflare-www-verify.md)
