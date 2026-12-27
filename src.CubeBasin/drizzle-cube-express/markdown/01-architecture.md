# drizzle-cube-express source map

This example mounts a cube router inside an Express server. The application owns the database connection and the surrounding middleware.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube-express`

Remote `git@github.com:cliftonc/drizzle-cube-express.git`

Revision `386bb54ad319469590cebe76d2b8fb7db7071a56` · 1.0.0 · TypeScript, JavaScript

Repository owner `cliftonc` · License record `No top-level license located`

## Package boundaries

- [drizzle-cube-express-example](02-drizzle-cube-express-example.md) — `package.json`

The inventory uses tracked files at the recorded revision. It counts 34 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["drizzle-cube-express"] --> N1["package.json"] --> N2["drizzle-cube-express-example"]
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
    N0["Read source excerpts"] --> N1["server.ts:46"]
    N0 --> N2["server.ts:54"]
    N0 --> N3["server.ts:62"]
```

## Entry points

Source `drizzle-cube-express/server.ts:46`

```ts
const extractSecurityContext = async (_req: any, _res: any) => {
  return {
    organisationId: 1,
```

Source `drizzle-cube-express/server.ts:54`

```ts
const cubeRouter = createCubeRouter({
  cubes: allCubes,
  drizzle: db as any,
```

Source `drizzle-cube-express/server.ts:62`

```ts
app.use('/', cubeRouter)

// Serve static files from client dist
```

## Continue

[First package](02-drizzle-cube-express-example.md) · [All repositories](../../README.md) · [drizzle-cube-fastify](../../drizzle-cube-fastify/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
