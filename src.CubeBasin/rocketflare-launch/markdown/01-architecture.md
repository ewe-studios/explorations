# rocketflare-launch source map

Launch includes the analytics plugin in a company console. Its activity cubes separate detailed events from a daily reporting table.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/rocketflare-launch`

Remote `git@github.com:rocketflare-dev/rocketflare-launch.git`

Revision `64f8d882090ae1d33668eadccc4a92ee71c24e85` · 0.1.0 · TypeScript, JavaScript

Repository owner `rocketflare-dev` · License record `LICENSE`

## Package boundaries

- [launch](02-launch.md) — `package.json`
- [@launch/cli](03-launch-cli.md) — `apps/cli/package.json`
- [@launch/evals](04-launch-evals.md) — `apps/evals/package.json`
- [@launch/web](05-launch-web.md) — `apps/web/package.json`
- [@launch/shared](06-launch-shared.md) — `packages/shared/package.json`
- [s6-rp](07-s6-rp.md) — `spikes/s6-oidc-issuer/package.json`
- [rfspike-db](08-rfspike-db.md) — `spikes/s3-neon-hyperdrive/worker/package.json`
- [rfspike-deploy](09-rfspike-deploy.md) — `spikes/s5-deploy-via-launch/app-repo/package.json`
- [rfspike-gw](10-rfspike-gw.md) — `spikes/s5-deploy-via-launch/gateway/package.json`
- [rfspike-issuer](11-rfspike-issuer.md) — `spikes/s6-oidc-issuer/issuer/package.json`
- [rfspike-sbx](12-rfspike-sbx.md) — `spikes/s7-sandbox/worker/package.json`

The inventory uses tracked files at the recorded revision. It counts 1898 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["rocketflare-launch"] --> N1["package.json"] --> N2["launch"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `apps/` | 1635 |
| `spikes/` | 68 |
| `packages/` | 56 |
| `docs/` | 41 |
| `scripts/` | 31 |
| `.claude/` | 27 |
| `spec/` | 14 |
| `.github/` | 5 |

## Verification targets

Test paths include `apps/cli/tests/admin-platform.test.ts`, `apps/cli/tests/admin.test.ts`, `apps/cli/tests/agents-answer.test.ts`, `apps/cli/tests/agents.test.ts`, `apps/cli/tests/ai-write.test.ts`, `apps/cli/tests/analytics.test.ts`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["apps/web/src/plugins/analytics/jobs/refresh-facts.ts:19"]
    N0 --> N2["apps/web/src/plugins/analytics/cubes/tenant-activity-daily.ts:12"]
    N0 --> N3["apps/web/src/plugins/analytics/cubes/security.ts:8"]
```

## Entry points

Source `rocketflare-launch/apps/web/src/plugins/analytics/jobs/refresh-facts.ts:19`

```ts
import type { JobOf } from '@launch/shared/jobs'
import type { ANALYTICS_REFRESH_FACTS_JOB } from '@launch/shared/plugins/analytics/index'
import type { JobCtx, JobHandler } from '@/plugins/api'
```

Source `rocketflare-launch/apps/web/src/plugins/analytics/cubes/tenant-activity-daily.ts:12`

```ts
import { tenantActivityDailyFacts } from '../db/schema/facts'
import { tenantIdOf } from './security'
import { usersCube } from './users'
```

Source `rocketflare-launch/apps/web/src/plugins/analytics/cubes/security.ts:8`

```ts
 * handler; `ctx.detached()` is the kit's answer, and this file consumes it.
 *
 * Every cube's `sql()` then scopes its base query with `tenantIdOf(ctx)`. The route is mounted
```

## Continue

[First package](02-launch.md) · [All repositories](../../README.md) · [rocketflare-plugins](../../rocketflare-plugins/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
