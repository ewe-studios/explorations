# drizzle-cube source map

Drizzle Cube translates business names into database operations. The host supplies tables, cube definitions, a database adapter and a function that resolves access for each caller.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube`

Remote `git@github.com:cliftonc/drizzle-cube.git`

Revision `66e9366bb507f947248874c7c01c64f174390c67` · 0.19.0 · TypeScript, JavaScript

Repository owner `cliftonc` · License record `LICENSE`

## Package boundaries

- [drizzle-cube](02-drizzle-cube.md) — `package.json`
- [consumer-server-express](03-consumer-server-express.md) — `consumers/server-express/package.json`
- [consumer-server-only](04-consumer-server-only.md) — `consumers/server-only/package.json`
- [consumer-vite-full-peers](05-consumer-vite-full-peers.md) — `consumers/vite-full-peers/package.json`
- [consumer-vite-minimal](06-consumer-vite-minimal.md) — `consumers/vite-minimal/package.json`
- [consumer-vite-react18](07-consumer-vite-react18.md) — `consumers/vite-react18/package.json`
- [consumer-vite-runtime](08-consumer-vite-runtime.md) — `consumers/vite-runtime/package.json`
- [consumer-webpack-full-peers](09-consumer-webpack-full-peers.md) — `consumers/webpack-full-peers/package.json`
- [consumer-webpack-minimal](10-consumer-webpack-minimal.md) — `consumers/webpack-minimal/package.json`

The inventory uses tracked files at the recorded revision. It counts 1443 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["drizzle-cube"] --> N1["package.json"] --> N2["drizzle-cube"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `src/` | 711 |
| `tests/` | 530 |
| `dev/` | 85 |
| `consumers/` | 24 |
| `perf/` | 17 |
| `docs/` | 13 |
| `.github/` | 11 |
| `.claude/` | 6 |
| `scripts/` | 4 |
| `.lastlight/` | 1 |
| `.vscode/` | 1 |

## Verification targets

Test paths include `tests/CLAUDE.md`, `tests/adapters/core-mcp-handler.test.ts`, `tests/adapters/cors-headers.test.ts`, `tests/adapters/cors-preflight.test.ts`, `tests/adapters/cube-http-handler.test.ts`, `tests/adapters/express.test.ts`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["src/adapters/hono/index.ts:266"]
    N0 --> N2["src/server/executor.ts:173"]
    N0 --> N3["src/server/executor.ts:184"]
```

## Entry points

Source `drizzle-cube/src/adapters/hono/index.ts:266`

```ts
  app.post(`${basePath}/load`, (c) => httpHandler.handleLoadPost(createHonoPort(c), baseContext(c)))
  app.get(`${basePath}/load`, (c) => httpHandler.handleLoadGet(createHonoPort(c), baseContext(c)))
  app.post(`${basePath}/batch`, (c) => httpHandler.handleBatchPost(createHonoPort(c), baseContext(c)))
```

Source `drizzle-cube/src/server/executor.ts:173`

```ts
      const mode = this.modeRouter.resolveMode(query)
      this.modeRouter.validateForMode(mode, cubes, query)
```

Source `drizzle-cube/src/server/executor.ts:184`

```ts
      // meaningfully. A future optimisation could split them out.
      const result = cached ?? await this.withRLSContext(securityContext, () =>
        this.executeQueryByModeWithCache(mode, cubes, query, securityContext, cacheKey)
```

## Continue

[First package](02-drizzle-cube.md) · [All repositories](../../README.md) · [basin-cube](../../basin-cube/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
