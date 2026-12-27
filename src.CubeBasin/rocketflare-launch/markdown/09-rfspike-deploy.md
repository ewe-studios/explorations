# rfspike-deploy

This experimental package isolates the deploy component. Verify deployment wiring before relying on it in the Launch application.

Source `rocketflare-launch/spikes/s5-deploy-via-launch/app-repo/package.json:1`. This page covers `spikes/s5-deploy-via-launch/app-repo` at `64f8d882090a`.

## Where the code lives

`spikes/s5-deploy-via-launch/app-repo/src/index.js`, `spikes/s5-deploy-via-launch/app-repo/launch.mjs`, `spikes/s5-deploy-via-launch/app-repo/migrate.mjs`.


```mermaid
flowchart TD
    N0["rocketflare-launch source tree"] --> N1["spikes/s5-deploy-via-launch/app-repo"] --> N2["package.json"] --> N3["rfspike-deploy"]
```

## Dependency boundary

Declared dependencies include `@neondatabase/serverless`, `postgres`, `wrangler`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["rfspike-deploy"] --> N1["@neondatabase/serverless"]
```

## Source coverage

This directory contains 9 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `spikes/s5-deploy-via-launch/app-repo/launch.mjs` · 6 matches
- `spikes/s5-deploy-via-launch/app-repo/migrate.mjs` · 1 matches

## Read the implementation

Source `rocketflare-launch/spikes/s5-deploy-via-launch/app-repo/src/index.js:1`

```js
import { neon } from '@neondatabase/serverless'

// A stand-in app: static assets, a KV binding, and Neon over HTTP with the Worker secret DATABASE_URL.
export default {
```

Source `rocketflare-launch/spikes/s5-deploy-via-launch/app-repo/launch.mjs:3`

```mjs
import { appendFileSync, readdirSync, readFileSync, statSync } from 'node:fs'
import { basename, join, relative } from 'node:path'
import postgres from 'postgres'
```

Source `rocketflare-launch/spikes/s5-deploy-via-launch/app-repo/migrate.mjs:3`

```mjs
import postgres from 'postgres'

const sql = postgres(process.env.MIGRATOR_URL, { max: 1, onnotice: () => {} })
await sql`create table if not exists deploys (run_id text, env text, sha text, at timestamptz default now())`
```

## Verification

**Integration check.** Resolve `@neondatabase/serverless` in the environment that builds `rfspike-deploy`. Record the version before comparing results across deployments.

## Continue

[rocketflare-launch](00-overview.md) · [Local index](README.md) · [Next chapter](10-rfspike-gw.md)
