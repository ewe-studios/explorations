# rfspike-db

This experimental package isolates the db component. Verify deployment wiring before relying on it in the Launch application.

Source `rocketflare-launch/spikes/s3-neon-hyperdrive/worker/package.json:1`. This page covers `spikes/s3-neon-hyperdrive/worker` at `64f8d882090a`.

## Where the code lives

`spikes/s3-neon-hyperdrive/worker/index.js`.


```mermaid
flowchart TD
    N0["rocketflare-launch source tree"] --> N1["spikes/s3-neon-hyperdrive/worker"] --> N2["package.json"] --> N3["rfspike-db"]
```

## Dependency boundary

Declared dependencies include `postgres`, `@neondatabase/serverless`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["rfspike-db"] --> N1["postgres"]
```

## Source coverage

This directory contains 4 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `spikes/s3-neon-hyperdrive/worker/index.js` · 1 matches

## Read the implementation

Source `rocketflare-launch/spikes/s3-neon-hyperdrive/worker/index.js:1`

```js
import postgres from 'postgres'
import { neon, Pool } from '@neondatabase/serverless'

// Three ways a Rocketflare app could reach its Neon branch, timed side by side:
```

Source `rocketflare-launch/spikes/s3-neon-hyperdrive/worker/index.js:16`

```js
export default {
  async fetch(req, env, ctx) {
    const path = new URL(req.url).pathname
    const q = 'select 1 as ok, current_user, current_database()'
```

Source `rocketflare-launch/spikes/s3-neon-hyperdrive/worker/package.json:1`

```json
{ "name": "rfspike-db", "private": true, "type": "module",
```

## Verification

**Integration check.** Resolve `postgres` in the environment that builds `rfspike-db`. Record the version before comparing results across deployments.

## Continue

[rocketflare-launch](00-overview.md) · [Local index](README.md) · [Next chapter](09-rfspike-deploy.md)
