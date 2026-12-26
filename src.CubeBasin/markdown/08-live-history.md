# Combine live and historical data with a cutoff

Start with separate cards. A live booking count and a historical event count describe different things. A combined total is valid only after both stores represent the same business fact at the same grain.

```mermaid
flowchart TD
    N0["Business transaction"] --> N1["Outbox"] --> N2["Publisher"] --> N3["Raw events"] --> N4["Curated facts"]
```


Source `basin-cube/workers/app/migrations/0001_bookings.sql:2`

```sql
CREATE TABLE bookings (
  id INTEGER PRIMARY KEY,
  org_id TEXT NOT NULL,
  coach TEXT NOT NULL,
  amount REAL NOT NULL,
  booked_at INTEGER NOT NULL
);
```


Source `icelight/workers/query-api/src/query/schema/events.ts:20`

```ts
export const events = analytics.table('events', {
  // Pipeline-added timestamp
  __ingest_ts: timestamp('__ingest_ts', { mode: 'date' }),

  // Event identification
  messageId: text('message_id').notNull(),
  type: text('type').notNull(), // 'track' | 'identify' | 'page' | 'screen' | 'group' | 'alias'
```

## Proposed migration for a booked revenue report

The D1 example stores an amount as a real number and a booking date as an integer. The event table has a message identifier and nested properties. Neither schema implements the following protocol.

1. In one atomic business operation, persist a booking change and an outbox row. Give each tenant a durable ordered change position. Persist immutable amount deltas in minor units.
2. Publish pending changes with stable identifiers. Keep the outbox available for reconciliation. Record acknowledgement without declaring historical completeness.
3. Deduplicate into a historical fact table keyed by tenant and change position. Validate currency, count, totals and identifiers against the source ledger.
4. Publish a report generation with a cutoff W only after every required change through W is accounted for. Use a stable generation or immutable prefix for readers.
5. At request start, capture the generation and a live upper position H. Read history through W. Read live changes greater than W through H. Apply the same effective-time interval on both sides.
6. Return the generation, W, H and source freshness. If either part fails, mark the result incomplete. Never silently replace a failed side with zero.

## Prove the boundary

| Position | Effective day | Delta | History at first check |
|---|---|---|---|
| 41 | Monday | +500 | present |
| 42 | Monday | +700 | missing |
| 43 | Tuesday | +300 | present |
| 44 | Monday | -100 | pending correction |

With W equal to 41 and H equal to 44, history contributes 500. The live range contributes 900. The total is 1400. Monday is 1100. If the reader used the largest observed position 43 as the cutoff, it would omit 700. After position 42 arrives, advance W to 43. History contributes 1500 and the live correction subtracts 100. The total remains 1400.



```mermaid
flowchart TD
    N0["Complete prefix in history"] --> N1["Cutoff per tenant"] --> N2["Remaining live changes"] --> N3["Combined result"]
```

**Key insight.** Event time chooses the reporting period. Change position chooses the source. A late correction can affect Monday without belonging to the historical prefix. A mutable current-state table alone cannot reproduce the missing deltas.


Source `rocketflare-launch/apps/web/src/plugins/analytics/jobs/refresh-facts.ts:25`

```ts
export async function refreshFactsForTenant(
  job: JobOf<typeof ANALYTICS_REFRESH_FACTS_JOB>,
  { db, logger }: JobCtx
): Promise<void> {
  const { tenantId, table } = job.payload
  if (table) {
    const result = await refreshFactTable(db, table, { tenantId, logger })
```

## Recovery rules

Keep generations immutable while queries use them. Include the generation in cache keys. Publish a repaired generation after replay and retain the prior generation until readers finish. If a source has gaps by design, compare with a manifest of committed identifiers. Do not wait forever for unused sequence numbers. Block cleanup until a replay drill succeeds. Launch demonstrates a tenant-specific refresh job. The generation protocol here is a proposed extension.

## Continue

[Product guide](README.md) · [All repositories](../README.md) · [Next chapter](09-operations.md)
