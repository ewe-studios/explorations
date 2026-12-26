---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/rocketflare-launch
repository: git@github.com:rocketflare-dev/rocketflare-launch.git
explored_at: 2026-12-26T16:02:59+00:00
language: TypeScript, JavaScript
---
# rocketflare-launch — Refresh analytical facts in a real host

Launch includes the analytics plugin in a company console. Its activity cubes separate detailed events from a daily reporting table.

[All repositories](../README.md) · [rocketflare-plugins](../rocketflare-plugins/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The manual refresh route enqueues a job. The payload carries the tenant resolved by the route. The consumer awaits the rebuild. A thrown error requests retry. A normal return acknowledges the job. The scheduled rebuild can have a broader scope than the request job. Keep those paths separate.

```mermaid
flowchart TD
    N0["Refresh request"] --> N1["Tenant job"] --> N2["Fact rebuild"] --> N3["Daily cube"]
```

## What to check in a product

**Key insight.** A daily activity total can lag the detail view even if both queries succeed. Record the last successful refresh per tenant. During a retry keep the last complete version visible. Compare the day against source events before advancing that marker.

```mermaid
flowchart TD
    N0["Tenant A"] --> N1["Rebuild A"] --> N2["Compare tenant B unchanged"]
```

## Source evidence

Source `rocketflare-launch/apps/web/src/plugins/analytics/jobs/refresh-facts.ts:19`

```ts
import type { JobOf } from '@launch/shared/jobs'
import type { ANALYTICS_REFRESH_FACTS_JOB } from '@launch/shared/plugins/analytics/index'
import type { JobCtx, JobHandler } from '@/plugins/api'
import { jobCtx } from '@/plugins/api'
import { refreshAllFactTables, refreshFactTable } from '../services/fact-tables'
```

Source `rocketflare-launch/apps/web/src/plugins/analytics/cubes/tenant-activity-daily.ts:12`

```ts
import { tenantActivityDailyFacts } from '../db/schema/facts'
import { tenantIdOf } from './security'
import { usersCube } from './users'

export const tenantActivityDailyCube: Cube = defineCube('TenantActivityDaily', {
  title: 'Daily Activity',
```

Source `rocketflare-launch/apps/web/src/plugins/analytics/cubes/security.ts:8`

```ts
 * handler; `ctx.detached()` is the kit's answer, and this file consumes it.
 *
 * Every cube's `sql()` then scopes its base query with `tenantIdOf(ctx)`. The route is mounted
 * behind the kit's auth middleware, so a missing tenant here is a wiring bug, not an expected
 * path — it throws.
 */
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/rocketflare-launch`

Remote `git@github.com:rocketflare-dev/rocketflare-launch.git`

Revision `64f8d882090ae1d33668eadccc4a92ee71c24e85` · 0.1.0 · TypeScript, JavaScript

Repository owner `rocketflare-dev` · License record `LICENSE`
