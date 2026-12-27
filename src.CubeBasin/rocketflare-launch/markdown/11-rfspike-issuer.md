# rfspike-issuer

This experimental package isolates the issuer component. Verify deployment wiring before relying on it in the Launch application.

Source `rocketflare-launch/spikes/s6-oidc-issuer/issuer/package.json:1`. This page covers `spikes/s6-oidc-issuer/issuer` at `64f8d882090a`.

## Where the code lives

`spikes/s6-oidc-issuer/issuer/src/index.js`.

Selected declarations and module names in source order include `Codes`.


```mermaid
flowchart TD
    N0["rocketflare-launch source tree"] --> N1["spikes/s6-oidc-issuer/issuer"] --> N2["package.json"] --> N3["rfspike-issuer"]
```

## Dependency boundary

Declared dependencies include `jose`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["rfspike-issuer"] --> N1["jose"]
```

## Source coverage

This directory contains 4 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `spikes/s6-oidc-issuer/issuer/src/index.js` · 14 matches

## Read the implementation

Source `rocketflare-launch/spikes/s6-oidc-issuer/issuer/src/index.js:4`

```js
import { DurableObject } from 'cloudflare:workers'
import { SignJWT, importJWK, jwtVerify } from 'jose'

// --- Single-use authorization codes: get-and-delete in one Durable Object call is atomic. -------
```

Source `rocketflare-launch/spikes/s6-oidc-issuer/issuer/src/index.js:8`

```js
export class Codes extends DurableObject {
  async put(code, value) {
    await this.ctx.storage.put(code, value)
  }
```

Source `rocketflare-launch/spikes/s6-oidc-issuer/issuer/src/index.js:20`

```js
const USERS = {
  alice: { sub: 'usr_01alice', email: 'alice@example.com', name: 'Alice', groups: ['finance'] },
  bob: { sub: 'usr_02bob', email: 'bob@example.com', name: 'Bob', groups: ['eng'] },
}
```

## Verification

**Integration check.** Resolve `jose` in the environment that builds `rfspike-issuer`. Record the version before comparing results across deployments.

## Continue

[rocketflare-launch](00-overview.md) · [Local index](README.md) · [Next chapter](12-rfspike-sbx.md)
