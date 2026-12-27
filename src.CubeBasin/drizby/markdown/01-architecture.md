# drizby source map

Drizby puts an exploration interface over multiple database connections. Each managed connection supplies its own semantic layer.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizby`

Remote `git@github.com:cliftonc/drizby.git`

Revision `d2d7c70e54ba45b18d1f548fec252d99336e7e5a` · 0.1.56 · TypeScript, JavaScript

Repository owner `cliftonc` · License record `LICENSE`

## Package boundaries

- [drizby](02-drizby.md) — `package.json`

The inventory uses tracked files at the recorded revision. It counts 203 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["drizby"] --> N1["package.json"] --> N2["drizby"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `client/` | 76 |
| `src/` | 57 |
| `drizzle/` | 24 |
| `tests/` | 16 |
| `scripts/` | 5 |
| `.github/` | 2 |
| `.bg-shell/` | 1 |
| `docs/` | 1 |
| `schema/` | 1 |

## Verification targets

Test paths include `tests/CLAUDE.md`, `tests/connection-masking.test.ts`, `tests/cube-compiler.test.ts`, `tests/fixtures/metabase-cards.json`, `tests/fixtures/metabase-dashboard-1.json`, `tests/fixtures/metabase-databases.json`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["app.ts:230"]
    N0 --> N2["app.ts:279"]
    N0 --> N3["app.ts:314"]
```

## Entry points

Source `drizby/app.ts:230`

```ts
async function requireBearerOrSessionAuth(c: any, next: any) {
  c.set('db', db as DrizzleDatabase)
```

Source `drizby/app.ts:279`

```ts
async function getCubeApp(connectionId: number) {
  if (cubeAppCache.has(connectionId)) return cubeAppCache.get(connectionId)!
```

Source `drizby/app.ts:314`

```ts
export function invalidateCubeAppCache(connectionId?: number) {
  if (connectionId !== undefined) cubeAppCache.delete(connectionId)
  else cubeAppCache.clear()
```

## Continue

[First package](02-drizby.md) · [All repositories](../../README.md) · [drizzle-cube](../../drizzle-cube/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
