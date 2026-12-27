# icelight source map

Icelight writes behavioral events and reads them through a separate Worker. The read side also stores dashboard definitions in D1. Those records describe charts. They do not contain the event history.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/icelight`

Remote `git@github.com:cliftonc/icelight.git`

Revision `901cfdc5e6c84cc66a88d6f0ddc6a33bd3e4488a` · 0.1.0 · TypeScript, JavaScript

Repository owner `cliftonc` · License record `LICENSE`

## Package boundaries

- [icelight](02-icelight.md) — `package.json`
- [@icelight/core](03-icelight-core.md) — `packages/core/package.json`
- [@icelight/sql-guard](04-icelight-sql-guard.md) — `packages/sql-guard/package.json`
- [event-ingest](05-event-ingest.md) — `workers/event-ingest/package.json`
- [query-api](06-query-api.md) — `workers/query-api/package.json`
- [query-api-ui](07-query-api-ui.md) — `workers/query-api/ui/package.json`

The inventory uses tracked files at the recorded revision. It counts 174 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["icelight"] --> N1["package.json"] --> N2["icelight"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `workers/` | 82 |
| `scripts/` | 62 |
| `packages/` | 12 |
| `docs/` | 5 |
| `templates/` | 2 |

## Verification targets

The inventory found no separate test path by naming convention. Check inline tests and use the overview scenario.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["workers/event-ingest/src/batch.ts:55"]
    N0 --> N2["packages/core/src/validation.ts:128"]
    N0 --> N3["workers/query-api/src/query/handler.ts:348"]
```

## Entry points

Source `icelight/workers/event-ingest/src/batch.ts:55`

```ts

  const validation = validateBatch(data);
  if (!validation.valid) {
```

Source `icelight/packages/core/src/validation.ts:128`

```ts
export function flattenEvent(event: AnalyticsEvent, receivedAt: string): FlattenedEvent {
  const receivedAtIso = toIsoString(receivedAt) || new Date().toISOString();
```

Source `icelight/workers/query-api/src/query/handler.ts:348`

```ts
  const schema = { events };
  const db = createBasinDrizzle(getBasinConfig(c.env), schema);
```

## Continue

[First package](02-icelight.md) · [All repositories](../../README.md) · [houston](../../houston/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
