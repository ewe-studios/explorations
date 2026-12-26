---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/icelight
repository: git@github.com:cliftonc/icelight.git
explored_at: 2026-12-26T16:02:59+00:00
language: TypeScript, JavaScript
---
# icelight — Product events on Iceberg

Icelight writes behavioral events and reads them through a separate Worker. The read side also stores dashboard definitions in D1. Those records describe charts. They do not contain the event history.

[All repositories](../README.md) · [houston](../houston/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The ingest Worker validates a complete batch before it maps any row. Every row gets the same receipt time. The sink projects all stream fields into analytics.events. The read Worker registers Events on a Postgres dialect compiler. The proxy translates that dialect and sends text to Basin. The dashboard can use the same semantic endpoint as an agent.

```mermaid
flowchart TD
    N0["Event"] --> N1["Ingest Worker"] --> N2["Pipeline"] --> N3["Iceberg table"]
```

## What to check in a product

**Key insight.** Send two identical purchases with the same messageId. The code retains both identifiers and calls send with both rows. The purchase measure counts matching rows. Supplying an identifier alone cannot enforce uniqueness. Keep the raw record and reconcile by business key before reporting booked revenue.

```mermaid
flowchart TD
    N0["Events cube"] --> N1["Postgres proxy"] --> N2["Basin SQL"] --> N3["Result rows"]
```

## Source evidence

Source `icelight/workers/event-ingest/src/batch.ts:55`

```ts

  const validation = validateBatch(data);
  if (!validation.valid) {
    return { success: false, events: [], errors: validation.errors };
  }
```

Source `icelight/packages/core/src/validation.ts:128`

```ts
export function flattenEvent(event: AnalyticsEvent, receivedAt: string): FlattenedEvent {
  const receivedAtIso = toIsoString(receivedAt) || new Date().toISOString();

  return {
    message_id: event.messageId || generateMessageId(),
    type: event.type,
```

Source `icelight/workers/query-api/src/query/handler.ts:348`

```ts
  const schema = { events };
  const db = createBasinDrizzle(getBasinConfig(c.env), schema);

  // Basin SQL is close to the Postgres dialect, so use drizzle-cube's postgres adapter
  const semanticLayer = new SemanticLayerCompiler({
    drizzle: db,
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/icelight`

Remote `git@github.com:cliftonc/icelight.git`

Revision `901cfdc5e6c84cc66a88d6f0ddc6a33bd3e4488a` · 0.1.0 · TypeScript, JavaScript

Repository owner `cliftonc` · License record `LICENSE`
