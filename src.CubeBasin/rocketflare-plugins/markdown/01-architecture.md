# rocketflare-plugins source map

The analytics plugin contributes a service, dashboard contracts and cube tools to a host. Its service is a model for connecting application permissions to the query compiler.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/rocketflare-plugins`

Remote `git@github.com:rocketflare-dev/rocketflare-plugins.git`

Revision `032711337618e1d01de8c87596da21b432dbc959` · use revision for version · TypeScript, JavaScript

Repository owner `rocketflare-dev` · License record `LICENSE`

## Package boundaries

- [rocketflare-plugins](02-rocketflare-plugins.md) — `package.json`
- [@rocketflare/plugin-analytics](03-rocketflare-plugin-analytics.md) — `plugins/analytics/package.json`
- [@rocketflare/plugin-connectors](04-rocketflare-plugin-connectors.md) — `plugins/connectors/package.json`
- [@rocketflare/plugin-freeagent](05-rocketflare-plugin-freeagent.md) — `plugins/freeagent/package.json`
- [@rocketflare/plugin-global-search](06-rocketflare-plugin-global-search.md) — `plugins/global-search/package.json`
- [@rocketflare/plugin-guide](07-rocketflare-plugin-guide.md) — `plugins/guide/package.json`
- [@rocketflare/plugin-inbox](08-rocketflare-plugin-inbox.md) — `plugins/inbox/package.json`
- [@rocketflare/plugin-issue-reports](09-rocketflare-plugin-issue-reports.md) — `plugins/issue-reports/package.json`
- [@rocketflare/plugin-m365](10-rocketflare-plugin-m365.md) — `plugins/m365/package.json`
- [@rocketflare/plugin-web-knowledge](11-rocketflare-plugin-web-knowledge.md) — `plugins/web-knowledge/package.json`

The inventory uses tracked files at the recorded revision. It counts 678 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["rocketflare-plugins"] --> N1["package.json"] --> N2["rocketflare-plugins"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `plugins/` | 660 |
| `scripts/` | 7 |
| `.github/` | 4 |
| `.claude/` | 1 |

## Verification targets

Test paths include `plugins/analytics/scaffold/apps/web/src/plugins/analytics/tests/api/routes/analytics-pages-order.test.ts`, `plugins/analytics/scaffold/apps/web/src/plugins/analytics/tests/api/routes/analytics-pages.test.ts`, `plugins/analytics/scaffold/apps/web/src/plugins/analytics/tests/api/routes/assembly.test.ts`, `plugins/analytics/scaffold/apps/web/src/plugins/analytics/tests/api/routes/dashboard-visibility.test.ts`, `plugins/analytics/scaffold/apps/web/src/plugins/analytics/tests/api/routes/notebooks.test.ts`, `plugins/analytics/scaffold/apps/web/src/plugins/analytics/tests/ui/helpers/analytics.ts`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["plugins/analytics/src/services/cube-api.ts:32"]
    N0 --> N2["plugins/analytics/src/services/cube-api.ts:45"]
    N0 --> N3["plugins/analytics/src/testing.ts:15"]
```

## Entry points

Source `rocketflare-plugins/plugins/analytics/src/services/cube-api.ts:32`

```ts
export async function serveCubeApiAs(ctx: RequestCtx, request: Request): Promise<Response> {
  ctx.guard('read', ANALYTICS_SUBJECT)
  if (await batchTooLong(request)) {
```

Source `rocketflare-plugins/plugins/analytics/src/services/cube-api.ts:45`

```ts
}

/** Malformed JSON is the library's to answer; only a readable, over-long batch is refused here. */
```

Source `rocketflare-plugins/plugins/analytics/src/testing.ts:15`

```ts
export interface CubeIsolationCase {
  /** The cube's `name`, which is what the coverage assertion matches on. */
  cube: string
```

## Continue

[First package](02-rocketflare-plugins.md) · [All repositories](../../README.md) · [rocketflare-launch](../../rocketflare-launch/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
