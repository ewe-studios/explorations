# houston source map

Houston analyzes logs, spans and metrics. Its telemetry model is useful when a product owner wants to explain a change in conversion with a change in service behavior.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/houston`

Remote `git@github.com:rocketflare-dev/houston.git`

Revision `15edbd4545ab7ad3f9c4215a9680ffbe45776726` · 0.1.0 · TypeScript, JavaScript

Repository owner `rocketflare-dev` · License record `LICENSE`

## Package boundaries

- [houston](02-houston.md) — `package.json`
- [@rocketflare/houston](03-rocketflare-houston.md) — `cli/package.json`
- [@rocketflare/houston-otel](04-rocketflare-houston-otel.md) — `otel/package.json`

The inventory uses tracked files at the recorded revision. It counts 467 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["houston"] --> N1["package.json"] --> N2["houston"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `worker/` | 127 |
| `shared/` | 98 |
| `src/` | 84 |
| `cli/` | 38 |
| `otel/` | 33 |
| `scripts/` | 19 |
| `migrations/` | 15 |
| `.claude/` | 9 |
| `docs/` | 8 |
| `basin/` | 7 |
| `public/` | 7 |
| `.github/` | 2 |
| `actions/` | 2 |
| `skills/` | 1 |

## Verification targets

Test paths include `cli/src/api.test.ts`, `cli/src/commands/cube.test.ts`, `cli/src/commands/deploy.test.ts`, `cli/src/commands/issues.test.ts`, `cli/src/commands/notebook.test.ts`, `cli/src/commands/overview.test.ts`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["worker/cube.ts:28"]
    N0 --> N2["shared/signals.ts:38"]
    N0 --> N3["worker/lib/cube/scope.ts:21"]
```

## Entry points

Source `houston/worker/cube.ts:28`

```ts
async function forward(c: Context<AppEnv>) {
  const url = new URL(c.req.url)
  const body = c.req.method === 'POST' ? await c.req.text() : undefined
```

Source `houston/shared/signals.ts:38`

```ts
export function scopeBounds(projectIds: readonly string[], window: { from: number; to: number }, now: number): Bound[] {
  const { from, to } = window
  const b: Bound[] = [
```

Source `houston/worker/lib/cube/scope.ts:21`

```ts

/** `project_id IN (…) AND ts >= from AND ts < to AND __ingest_ts >= from − 10 min [AND __ingest_ts < to + 60 min]`. */
export function scopedWhere(t: SignalTable, ctx: CubeContext): SQL {
```

## Continue

[First package](02-houston.md) · [All repositories](../../README.md) · [icelight](../../icelight/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
