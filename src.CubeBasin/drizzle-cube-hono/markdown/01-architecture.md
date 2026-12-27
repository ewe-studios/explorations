# drizzle-cube-hono source map

This example puts query handling and saved analysis routes on one Hono application. It shows where a Worker host can attach business context.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube-hono`

Remote `git@github.com:cliftonc/drizzle-cube-hono.git`

Revision `c7babdd19aaea15ff70d0fe9d268efa832c492f8` · 1.0.0 · TypeScript, JavaScript

Repository owner `cliftonc` · License record `No top-level license located`

## Package boundaries

- [drizzle-cube-hono](02-drizzle-cube-hono.md) — `package.json`

The inventory uses tracked files at the recorded revision. It counts 42 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["drizzle-cube-hono"] --> N1["package.json"] --> N2["drizzle-cube-hono"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `client/` | 10 |
| `drizzle/` | 9 |
| `src/` | 5 |
| `scripts/` | 3 |
| `.github/` | 1 |

## Verification targets

The inventory found no separate test path by naming convention. Check inline tests and use the overview scenario.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["app.ts:34"]
    N0 --> N2["app.ts:162"]
    N0 --> N3["app.ts:177"]
```

## Entry points

Source `drizzle-cube-hono/app.ts:34`

```ts
  // For development/demo purposes, allow requests without auth
  if (!authHeader) {
    console.log('⚠️  No authorization header - using default demo user (organisation: 1)')
```

Source `drizzle-cube-hono/app.ts:162`

```ts
const cubeApp = createCubeApp({
  cubes: allCubes,
  drizzle: db,
```

Source `drizzle-cube-hono/app.ts:177`

```ts
app.route('/', cubeApp)

// Mount analytics pages API with database access
```

## Continue

[First package](02-drizzle-cube-hono.md) · [All repositories](../../README.md) · [drizzle-cube-nextjs](../../drizzle-cube-nextjs/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
