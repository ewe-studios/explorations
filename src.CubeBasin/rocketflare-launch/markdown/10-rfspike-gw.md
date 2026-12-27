# rfspike-gw

This experimental package isolates the gw component. Verify deployment wiring before relying on it in the Launch application.

Source `rocketflare-launch/spikes/s5-deploy-via-launch/gateway/package.json:1`. This page covers `spikes/s5-deploy-via-launch/gateway` at `64f8d882090a`.

## Where the code lives

`spikes/s5-deploy-via-launch/gateway/src/index.js`.

Selected declarations and module names in source order include `Tickets`.


```mermaid
flowchart TD
    N0["rocketflare-launch source tree"] --> N1["spikes/s5-deploy-via-launch/gateway"] --> N2["package.json"] --> N3["rfspike-gw"]
```

## Dependency boundary

Declared dependencies include `jose`, `smol-toml`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["rfspike-gw"] --> N1["jose"]
```

## Source coverage

This directory contains 4 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `spikes/s5-deploy-via-launch/gateway/src/index.js` · 16 matches

## Read the implementation

Source `rocketflare-launch/spikes/s5-deploy-via-launch/gateway/src/index.js:15`

```js
import { DurableObject } from 'cloudflare:workers'
import { createRemoteJWKSet, jwtVerify } from 'jose'
import { parse as parseToml } from 'smol-toml'
```

Source `rocketflare-launch/spikes/s5-deploy-via-launch/gateway/src/index.js:19`

```js
const ISSUER = 'https://token.actions.githubusercontent.com'
const JWKS = createRemoteJWKSet(new URL(`${ISSUER}/.well-known/jwks`))

export class Tickets extends DurableObject {
```

Source `rocketflare-launch/spikes/s5-deploy-via-launch/gateway/src/index.js:35`

```js
const json = (body, status = 200) => Response.json(body, { status })

/** Verify a GitHub Actions OIDC token and map it to one app environment in the registry. */
async function caller(req, env) {
```

## Verification

**Integration check.** Resolve `jose` in the environment that builds `rfspike-gw`. Record the version before comparing results across deployments.

## Continue

[rocketflare-launch](00-overview.md) · [Local index](README.md) · [Next chapter](11-rfspike-issuer.md)
