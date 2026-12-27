# echo source map

Echo is a workspace chat application built on the same host family. It provides a concrete producer scenario for product analytics.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/echo`

Remote `git@github.com:rocketflare-dev/echo.git`

Revision `68a5dd9c3f3d9a4588fe56ed124e3f32286f8eac` · 0.7.2 · TypeScript, JavaScript

Repository owner `rocketflare-dev` · License record `LICENSE`

## Package boundaries

- [echo](02-echo.md) — `package.json`
- [@echo/cli](03-echo-cli.md) — `apps/cli/package.json`
- [@echo/evals](04-echo-evals.md) — `apps/evals/package.json`
- [@echo/web](05-echo-web.md) — `apps/web/package.json`
- [@rocketflare/kit-agents](06-rocketflare-kit-agents.md) — `packages/kit-agents/package.json`
- [@rocketflare/kit-ai](07-rocketflare-kit-ai.md) — `packages/kit-ai/package.json`
- [@rocketflare/kit-cli](08-rocketflare-kit-cli.md) — `packages/kit-cli/package.json`
- [@rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) — `packages/kit-contracts/package.json`
- [@rocketflare/kit-core](10-rocketflare-kit-core.md) — `packages/kit-core/package.json`
- [@rocketflare/kit-evals](11-rocketflare-kit-evals.md) — `packages/kit-evals/package.json`
- [@rocketflare/kit-examples](12-rocketflare-kit-examples.md) — `packages/kit-examples/package.json`
- [@rocketflare/kit-integrations](13-rocketflare-kit-integrations.md) — `packages/kit-integrations/package.json`
- [@rocketflare/kit-mcp](14-rocketflare-kit-mcp.md) — `packages/kit-mcp/package.json`
- [@rocketflare/kit-platform-cloudflare](15-rocketflare-kit-platform-cloudflare.md) — `packages/kit-platform-cloudflare/package.json`
- [@rocketflare/kit-sdk](16-rocketflare-kit-sdk.md) — `packages/kit-sdk/package.json`
- [@rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) — `packages/kit-testkit/package.json`
- [@rocketflare/kit-tools](18-rocketflare-kit-tools.md) — `packages/kit-tools/package.json`
- [@rocketflare/kit-ui](19-rocketflare-kit-ui.md) — `packages/kit-ui/package.json`
- [@rocketflare/plugin-example-feature](20-rocketflare-plugin-example-feature.md) — `packages/plugin-example-feature/package.json`
- [@rocketflare/plugin-global-search](21-rocketflare-plugin-global-search.md) — `packages/plugin-global-search/package.json`
- [@rocketflare/shared](22-rocketflare-shared.md) — `packages/shared/package.json`

The inventory uses tracked files at the recorded revision. It counts 3415 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["echo"] --> N1["package.json"] --> N2["echo"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `packages/` | 2556 |
| `apps/` | 607 |
| `docs/` | 150 |
| `.claude/` | 79 |
| `.github/` | 3 |
| `LICENSES/` | 1 |

## Verification targets

Test paths include `apps/cli/tests/example-commands.test.ts`, `apps/evals/tests/compare.test.ts`, `apps/evals/tests/datasets.test.ts`, `apps/web/docker-compose.test.yml`, `apps/web/src/plugins/example-feature/tests/api/routes/assembly.test.ts`, `apps/web/src/plugins/example-feature/tests/api/routes/notes-order.test.ts`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["apps/web/src/api/index.ts:124"]
    N0 --> N2["apps/web/src/api/index.ts:145"]
    N0 --> N3["apps/web/src/api/index.ts:171"]
```

## Entry points

Source `echo/apps/web/src/api/index.ts:124`

```ts
export function createApp(units: readonly AppUnit[]): Hono<AppEnv> {
  const app = createRouter()
```

Source `echo/apps/web/src/api/index.ts:145`

```ts
  app.onError(errorHandler)
  app.notFound(notFoundHandler)
```

Source `echo/apps/web/src/api/index.ts:171`

```ts
  app.use('*', configMiddleware(kit.config))
  app.use(
    '*',
```

## Continue

[First package](02-echo.md) · [All repositories](../../README.md) · [rocketflare](../../rocketflare/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
