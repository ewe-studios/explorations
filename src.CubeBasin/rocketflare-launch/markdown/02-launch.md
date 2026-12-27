# launch

Launch — multi-tenant SaaS starter kit — pnpm workspace: apps/web (Hono API + React UI on Cloudflare Workers), apps/cli, packages/shared

Source `rocketflare-launch/package.json:1`. This page covers `.` at `64f8d882090a`.

## Where the code lives

`spikes/lib/worker.mjs`, `spikes/s2-flat-routes/wrangler-b/index.js`, `spikes/s1-worker-token/wrangler-a/index.js`, `scripts/plugin.mjs`, `spikes/teardown.mjs`, `scripts/deployer.mjs`.

Selected declarations and module names in source order include `echoWorker`, `uploadWorker`, `ensureWildcard`, `USAGE`, `parseArgs`, `Stop`, `splitRef`, `PROTOCOL`, `DeployerError`, `readToml`, `buildPayload`.


```mermaid
flowchart TD
    N0["rocketflare-launch source tree"] --> N1["Root"] --> N2["package.json"] --> N3["launch"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["launch"] --> N1["Selected code"] --> N2["worker.mjs"]
```

## Source coverage

This directory contains 178 tracked paths outside nested package directories. The index found declarations in 46. The following files have the most matches. Counts include fields and test helpers.

- `scripts/lib/plugin-lib.d.mts` · 118 matches
- `scripts/lib/plugin-lib.mjs` · 100 matches
- `scripts/bootstrap.mjs` · 64 matches
- `scripts/lib/upgrade-lib.d.mts` · 51 matches

## Read the implementation

Source `rocketflare-launch/spikes/lib/worker.mjs:1`

```mjs
import { cf } from './http.mjs'

/** A tiny module Worker that reports which Worker served the request, and echoes cookies. */
export function echoWorker(name) {
```

Source `rocketflare-launch/spikes/s2-flat-routes/wrangler-b/index.js:1`

```js
export default {
  async fetch(req) {
    const url = new URL(req.url)
    if (url.pathname === '/set-cookie') {
```

Source `rocketflare-launch/spikes/s1-worker-token/wrangler-a/index.js:1`

```js
export default {
  async fetch(req) {
    const url = new URL(req.url)
    if (url.pathname === '/set-cookie') {
```

## Verification

Declared script names include `dev`, `dev:stop`, `dev:status`, `dev:tunnel`, `dev:db:up`, `dev:db:down`, `dev:db:status`, `bootstrap`, `plugin`, `preflight`, `test:db:up`, `test:neon`.

**Scope check.** Use `package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[rocketflare-launch](00-overview.md) · [Local index](README.md) · [Next chapter](03-launch-cli.md)
