# rocketflare source map

Rocketflare supplies host infrastructure for applications and plugins. Analytics needs its membership decision, request database and route lifecycle.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/rocketflare`

Remote `git@github.com:rocketflare-dev/rocketflare.git`

Revision `9d7205085f7978d93b55e3ca84f19b5cf3923df2` · 1.17.1 · TypeScript, JavaScript

Repository owner `rocketflare-dev` · License record `LICENSE`

## Package boundaries

- [rocketflare](02-rocketflare.md) — `package.json`
- [@rocketflare/cli](03-rocketflare-cli.md) — `apps/cli/package.json`
- [@rocketflare/evals](04-rocketflare-evals.md) — `apps/evals/package.json`
- [@rocketflare/web](05-rocketflare-web.md) — `apps/web/package.json`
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
- [@rocketflare/shared](21-rocketflare-shared.md) — `packages/shared/package.json`

The inventory uses tracked files at the recorded revision. It counts 3824 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["rocketflare"] --> N1["package.json"] --> N2["rocketflare"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `packages/` | 2581 |
| `apps/` | 753 |
| `scripts/` | 217 |
| `docs/` | 160 |
| `.claude/` | 85 |
| `.github/` | 7 |
| `LICENSES/` | 1 |

## Verification targets

Test paths include `apps/cli/tests/example-commands.test.ts`, `apps/evals/tests/compare.test.ts`, `apps/evals/tests/datasets.test.ts`, `apps/web/docker-compose.test.yml`, `apps/web/src/plugins/example-feature/tests/api/routes/assembly.test.ts`, `apps/web/src/plugins/example-feature/tests/api/routes/notes-order.test.ts`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["apps/web/src/api/index.ts:8"]
    N0 --> N2["apps/web/src/api/index.ts:124"]
    N0 --> N3["apps/web/src/api/index.ts:167"]
```

## Entry points

Source `rocketflare/apps/web/src/api/index.ts:8`

```ts

import { aguiRouter } from '@rocketflare/kit-ai/chat/agui-router'
import { CORE_SUBJECTS } from '@rocketflare/kit-contracts/registry/permissions'
```

Source `rocketflare/apps/web/src/api/index.ts:124`

```ts

  // A unit's outside mounts (an exact path below /api, with a reason): a public one joins the
  // public mounts, an authed one the authed table. One on a kit route (read from the app built over
```

Source `rocketflare/apps/web/src/api/index.ts:167`

```ts
  app.use('*', contractsMiddleware(kit.contracts))
  // The kit's CSP takes the app's https origins (`APP_CSP_SOURCES`, `./csp-sources.ts`) and each
  //    unit's `cspSources`, checked here, when the app is built (`middleware/security-headers.ts`).
```

## Continue

[First package](02-rocketflare.md) · [All repositories](../../README.md) · [rocketflare-plugins](../../rocketflare-plugins/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
