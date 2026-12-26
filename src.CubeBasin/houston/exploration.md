---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/houston
repository: git@github.com:rocketflare-dev/houston.git
explored_at: 2026-12-26T16:02:59+00:00
language: JavaScript, TypeScript
---
# houston — Bounded telemetry queries

Houston analyzes logs, spans and metrics. Its telemetry model is useful when a product owner wants to explain a change in conversion with a change in service behavior.

[All repositories](../README.md) · [icelight](../icelight/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The forwarder reads the body to resolve scope. It passes the user identifier, optional project selection and time range to cubeContext. It rebuilds the request after possible range insertion and deletes the old content length. The cube predicate uses the same scopeBounds function as the query compiler. The lower time bound is inclusive. The upper bound is exclusive.

```mermaid
flowchart TD
    N0["Session or token"] --> N1["cubeContext"] --> N2["cubeApp"] --> N3["Signal cubes"]
```

## What to check in a product

**Key insight.** For a recent window the upper ingest margin may extend into the future. The helper omits that upper predicate until the margin lies in the past. Keep the event bound even then. A project filter selects data inside an authorized set. Never give a customer the all-project default without a membership decision.

```mermaid
flowchart TD
    N0["Project identifiers"] --> N1["Event window"] --> N2["Ingest margin"] --> N3["Scan bounds"]
```

## Source evidence

Source `houston/worker/cube.ts:28`

```ts
async function forward(c: Context<AppEnv>) {
  const url = new URL(c.req.url)
  const body = c.req.method === 'POST' ? await c.req.text() : undefined
  const ctx = await cubeContext(c.env.DB, {
    project: c.req.header(PROJECT_HEADER) || undefined,
    search: windowSearch(url.searchParams, c.req.header(RANGE_HEADER)),
```

Source `houston/shared/signals.ts:38`

```ts
export function scopeBounds(projectIds: readonly string[], window: { from: number; to: number }, now: number): Bound[] {
  const { from, to } = window
  const b: Bound[] = [
    { column: 'project_id', op: 'in', value: [...projectIds] },
    { column: 'ts', op: 'gte', value: from },
    { column: 'ts', op: 'lt', value: to },
```

Source `houston/worker/lib/cube/scope.ts:21`

```ts

/** `project_id IN (…) AND ts >= from AND ts < to AND __ingest_ts >= from − 10 min [AND __ingest_ts < to + 60 min]`. */
export function scopedWhere(t: SignalTable, ctx: CubeContext): SQL {
  const col = { project_id: t.projectId, ts: t.ts, __ingest_ts: t.ingestTs }
  // literals through compile.ts's quoting; no projects matches nothing (and the request never reaches Basin)
  const w = scopeBounds(ctx.projectIds, ctx.window, ctx.now).map((b) =>
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/houston`

Remote `git@github.com:rocketflare-dev/houston.git`

Revision `15edbd4545ab7ad3f9c4215a9680ffbe45776726` · 0.1.0 · TypeScript, JavaScript

Repository owner `rocketflare-dev` · License record `LICENSE`
