# drizzle-cube-fastify source map

Fastify installs cube handling as a plugin. The bootstrap code awaits registration alongside static assets and browser origin policy.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube-fastify`

Remote `git@github.com:cliftonc/drizzle-cube-fastify`

Revision `1c7e944699ece7d610ab343d511194ef0f25ac3e` · 1.0.0 · TypeScript, JavaScript

Repository owner `cliftonc` · License record `No top-level license located`

## Package boundaries

- [drizzle-cube-fastify-example](02-drizzle-cube-fastify-example.md) — `package.json`

The inventory uses tracked files at the recorded revision. It counts 34 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["drizzle-cube-fastify"] --> N1["package.json"] --> N2["drizzle-cube-fastify-example"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `client/` | 10 |
| `drizzle/` | 7 |
| `scripts/` | 3 |
| `.github/` | 1 |

## Verification targets

The inventory found no separate test path by naming convention. Check inline tests and use the overview scenario.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["server.ts:38"]
    N0 --> N2["server.ts:54"]
    N0 --> N3["server.ts:66"]
```

## Entry points

Source `drizzle-cube-fastify/server.ts:38`

```ts
const extractSecurityContext = async (_request: any) => {
  return {
    organisationId: 1,
```

Source `drizzle-cube-fastify/server.ts:54`

```ts
    await app.register(import('@fastify/cors'), {
      origin: ['http://localhost:4010', 'http://localhost:4011'],
      credentials: true
```

Source `drizzle-cube-fastify/server.ts:66`

```ts
    await app.register(cubePlugin, {
      cubes: allCubes,
      drizzle: db as any,
```

## Continue

[First package](02-drizzle-cube-fastify-example.md) · [All repositories](../../README.md) · [drizzle-cube-hono](../../drizzle-cube-hono/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
