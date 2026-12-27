# lastlight source map

Last Light runs software automation workflows. Its dispatcher offers a useful event boundary for an engineering analytics product.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/lastlight`

Remote `git@github.com:nearform/lastlight.git`

Revision `d3fc2143434c98a47dc0e0e868bfeba9eec93cb5` · 0.0.0 · TypeScript, JavaScript

Repository owner `nearform` · License record `LICENSE`

## Package boundaries

- [lastlight-monorepo](02-lastlight-monorepo.md) — `package.json`
- [lastlight-deploy-tools](03-lastlight-deploy-tools.md) — `.github/deploy-tools/package.json`
- [lastlight-evals](04-lastlight-evals.md) — `apps/evals/package.json`
- [lastlight-core](05-lastlight-core.md) — `apps/server/package.json`
- [lastlight-www](06-lastlight-www.md) — `apps/www/package.json`
- [agentic-pi](07-agentic-pi.md) — `packages/agentic-pi/package.json`
- [lastlight](08-lastlight.md) — `packages/cli/package.json`
- [lastlight-code-facts](09-lastlight-code-facts.md) — `packages/code-facts/package.json`
- [lastlight-shared](10-lastlight-shared.md) — `packages/shared/package.json`
- [lastlight-workflow-engine](11-lastlight-workflow-engine.md) — `packages/workflow-engine/package.json`
- [@lastlight/evals-dashboard](12-lastlight-evals-dashboard.md) — `apps/evals/dashboard/package.json`
- [@lastlight/dashboard](13-lastlight-dashboard.md) — `apps/server/dashboard/package.json`
- [daterange](14-daterange.md) — `apps/evals/datasets/code-fix/repos/codefix__date-range-off-by-one/package.json`
- [grouper](15-grouper.md) — `apps/evals/datasets/fix/repos-head/fix__env-mismatch-node-version/package.json`
- [poller](16-poller.md) — `apps/evals/datasets/fix/repos-head/fix__flaky-promoted/package.json`
- [poller](17-poller.md) — `apps/evals/datasets/fix/repos-head/fix__flaky-timeout/package.json`
- [retryer](18-retryer.md) — `apps/evals/datasets/fix/repos-head/fix__infra-dependent-e2e/package.json`
- [slugger](19-slugger.md) — `apps/evals/datasets/fix/repos-head/fix__reproducible-api-removal/package.json`
- [money](20-money.md) — `apps/evals/datasets/fix/repos-head/fix__upstream-broken-base-red/package.json`
- [grouper](21-grouper.md) — `apps/evals/datasets/fix/repos/fix__env-mismatch-node-version/package.json`
- [poller](22-poller.md) — `apps/evals/datasets/fix/repos/fix__flaky-promoted/package.json`
- [poller](23-poller.md) — `apps/evals/datasets/fix/repos/fix__flaky-timeout/package.json`
- [retryer](24-retryer.md) — `apps/evals/datasets/fix/repos/fix__infra-dependent-e2e/package.json`
- [slugger](25-slugger.md) — `apps/evals/datasets/fix/repos/fix__reproducible-api-removal/package.json`
- [money](26-money.md) — `apps/evals/datasets/fix/repos/fix__upstream-broken-base-red/package.json`

The inventory uses tracked files at the recorded revision. It counts 2246 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["lastlight"] --> N1["package.json"] --> N2["lastlight-monorepo"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `apps/` | 1721 |
| `packages/` | 334 |
| `docs/` | 137 |
| `plugins/` | 22 |
| `.github/` | 10 |
| `.claude/` | 3 |
| `.claude-plugin/` | 1 |
| `.lastlight/` | 1 |
| `scripts/` | 1 |

## Verification targets

Test paths include `apps/evals/dashboard/src/lib/format.test.ts`, `apps/evals/dashboard/src/lib/pipelineArtifacts.test.ts`, `apps/evals/dashboard/src/lib/recentRuns.test.ts`, `apps/evals/dashboard/src/lib/repeats.test.ts`, `apps/evals/dashboard/src/lib/router.test.ts`, `apps/evals/dashboard/src/lib/runGroups.test.ts`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["apps/server/src/engine/dispatcher.ts:76"]
    N0 --> N2["apps/server/src/engine/dispatcher.ts:145"]
    N0 --> N3["apps/server/src/engine/dispatcher.ts:173"]
```

## Entry points

Source `lastlight/apps/server/src/engine/dispatcher.ts:76`

```ts
export interface DispatchDeps {
  /**
   * The prompt-injection screen for an answer to a reply gate (default
```

Source `lastlight/apps/server/src/engine/dispatcher.ts:145`

```ts
export type DispatchOutcome =
  | { kind: "ignored"; reason: string }
  | { kind: "replied"; message: string }
```

Source `lastlight/apps/server/src/engine/dispatcher.ts:173`

```ts
export async function dispatch(
  inbound: EventEnvelope,
  deps: DispatchDeps,
```

## Continue

[First package](02-lastlight-monorepo.md) · [All repositories](../../README.md) · [echo](../../echo/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
