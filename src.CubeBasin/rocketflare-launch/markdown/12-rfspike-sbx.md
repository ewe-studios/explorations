# rfspike-sbx

This experimental package isolates the sbx component. Verify deployment wiring before relying on it in the Launch application.

Source `rocketflare-launch/spikes/s7-sandbox/worker/package.json:1`. This page covers `spikes/s7-sandbox/worker` at `64f8d882090a`.

## Where the code lives

`spikes/s7-sandbox/worker/src/index.js`.

Selected declarations and module names in source order include `OpenSession`, `LockedSession`.


```mermaid
flowchart TD
    N0["rocketflare-launch source tree"] --> N1["spikes/s7-sandbox/worker"] --> N2["package.json"] --> N3["rfspike-sbx"]
```

## Dependency boundary

Declared dependencies include `@cloudflare/sandbox`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["rfspike-sbx"] --> N1["@cloudflare/sandbox"]
```

## Source coverage

This directory contains 4 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `spikes/s7-sandbox/worker/src/index.js` · 4 matches

## Read the implementation

Source `rocketflare-launch/spikes/s7-sandbox/worker/src/index.js:4`

```js
import { ContainerProxy, Sandbox, getSandbox } from '@cloudflare/sandbox'

export { ContainerProxy }
```

Source `rocketflare-launch/spikes/s7-sandbox/worker/src/index.js:9`

```js
export class OpenSession extends Sandbox {}

/** Internet off except an allowlist. The model key never enters the sandbox. */
export class LockedSession extends Sandbox {
```

Source `rocketflare-launch/spikes/s7-sandbox/worker/src/index.js:80`

```js
const ns = (env, cls) => (cls === 'locked' ? env.LOCKED : env.OPEN)
const tail = (s, n = 2500) => (s && s.length > n ? '…' + s.slice(-n) : s)

export default {
```

## Verification

**Integration check.** Resolve `@cloudflare/sandbox` in the environment that builds `rfspike-sbx`. Record the version before comparing results across deployments.

## Continue

[rocketflare-launch](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
