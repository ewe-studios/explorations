# lastlight-www

Builds the public website and documentation navigation.

Source `lastlight/apps/www/package.json:1`. This page covers `apps/www` at `d3fc2143434c`.

## Where the code lives

`apps/www/astro.config.mjs`, `apps/www/scripts/sync-spec.mjs`, `apps/www/src/content.config.ts`, `apps/www/scripts/generate-md.mjs`, `apps/www/scripts/sync-releases.mjs`, `apps/www/src/data/docs-nav.ts`.

Selected declarations and module names in source order include `collections`, `DocsNavItem`, `DocsNavSection`, `docsNav`, `findDocTitle`, `SpecNavItem`, `getSpecNav`, `findSpecTitle`, `EvalsNavItem`, `EvalsNavSection`, `evalsNav`, `findEvalTitle`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["apps/www"] --> N2["package.json"] --> N3["lastlight-www"]
```

## Dependency boundary

Declared dependencies include `@astrojs/sitemap`, `astro`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["lastlight-www"] --> N1["@astrojs/sitemap"]
```

## Read the implementation

Source `lastlight/apps/www/astro.config.mjs:2`

```mjs
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// https://astro.build/config
```

Source `lastlight/apps/www/scripts/sync-spec.mjs:17`

```mjs
import { existsSync, mkdirSync, readdirSync, statSync, copyFileSync, rmSync } from 'node:fs';
import { join, resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
```

Source `lastlight/apps/www/src/content.config.ts:1`

```ts
import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'zod';
```

## Verification

Declared script names include `prepare`, `predev`, `dev`, `prebuild`, `build`, `preview`, `astro`, `deploy`, `sync-spec`, `sync-releases`.

**Integration check.** Resolve `@astrojs/sitemap` in the environment that builds `lastlight-www`. Record the version before comparing results across deployments.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](07-agentic-pi.md)
