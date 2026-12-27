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

Source `icelight/workers/query-api/src/query/schema/events.ts:36`

```ts
  // JSON fields (stored as JSON strings in Iceberg)
  properties: text('properties'), // JSON string
  traits: text('traits'), // JSON string
  context: text('context'), // JSON string

  // Timestamps (stored as microseconds in Iceberg)
  timestamp: timestamp('timestamp', { mode: 'date' }),
  sentAt: timestamp('sent_at', { mode: 'date' }),
  receivedAt: timestamp('received_at', { mode: 'date' }),
```

## What belongs in the sum

A tenant is one customer organization. Grain means the business meaning of one row. Use one signed change to one booking for one tenant in one currency. A newly booked amount increases the total. A refund decreases it. This measures booked value after adjustments. Settlement still belongs to the payment ledger.

The application owns a booking key. A message identifier identifies a delivery. Retries may repeat that identifier. A single booking can also have several distinct deliveries. Link each financial change to a durable position in its tenant ledger. Use the same position when sending it again.

## Proposed migration for a booked revenue report

The D1 example stores an amount as a real number and a booking date as an integer. The event table has a message identifier and nested properties. Neither schema implements the following protocol.

1. In one atomic business operation, persist a booking change and an outbox row. Give each tenant a durable ordered change position. Persist immutable amount deltas in minor units.
2. Publish pending changes with stable identifiers. Keep the outbox available for reconciliation. Record acknowledgement without declaring historical completeness.
3. Deduplicate into a historical fact table keyed by tenant and change position. Validate currency, count, totals and identifiers against the source ledger.
4. Publish a report generation with a cutoff W only after every required change through W is accounted for. Use a stable generation or immutable prefix for readers.
5. At request start, capture the generation and a live upper position H. Read history through W. Read live changes greater than W through H. Apply the same effective-time interval on both sides.
6. Return the generation, W, H and source freshness. If either part fails, mark the result incomplete. Never silently replace a failed side with zero.

### Start a ledger on a running system

For a first migration, briefly pause writes for one tenant. Finish all outstanding transactions. Capture that tenant’s current booking state and record a migration identifier. Create one opening entry per booking. Deduplicate the seed on tenant, migration and booking. Enable the new writer before resuming changes. Reconcile the opening sum to the original balance. If writes cannot pause, use an equivalent consistent snapshot with a recorded change boundary and replay only subsequent changes.

The sample database has no currency column. Get currency from an authoritative order record or an approved single-currency tenant configuration. Reject ambiguous rows. Prefer the original decimal price. If only a floating-point value survives, record that limitation. Convert its round-trip decimal representation with a declared currency scale and rounding policy. For example, with two decimal places and half-even rounding, 12.345 becomes 1234 minor units. Reconcile the difference against invoices before publication. Retain the original input and rounding adjustment.

Label opening entries as balances at migration time. A current balance cannot recover the original booking and correction dates. Backfill earlier movements only from an independent journal. Otherwise mark earlier periods unavailable.

### Hold a consistent read

The proposed outbox is a durable table of changes pending delivery. It shares the booking transaction. The live ledger retains committed changes even after delivery. Serialize writers per tenant by updating a tenant counter in the same transaction. Hold the write lock until commit. A failed transaction rolls back both the change and counter. An earlier position cannot commit after a later one under this protocol.

W is the highest position that reconciliation proves complete in one published historical generation. H is the highest committed position in the live read snapshot. Capture the generation and its W before opening that snapshot. Pin the generation and the required ledger range with a reader lease. Release it after reading both sides. Cleanup must honor active leases. On lease expiry discard the partial answer and restart.

For a dense ledger, verify H minus W distinct positions in the live interval before filtering by day or currency. For a sparse ledger, compare the actual key set with the committed manifest. A count alone cannot distinguish a gap from a duplicate. If the reader sees H below W, retry against a current source. If the range was pruned, select a newer verified generation or restore it from the retained journal. Return an incomplete report with the missing range if recovery fails.

## Prove the boundary

Assume one tenant and one currency. Amounts are minor units. The opening balance through position 40 is zero. The historical reader excludes position 43 while W is 41 even though the sink already contains it. The live reader includes it once.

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


## Run the example

Run `node reconcile.mjs` from the library directory with Node.js 26. The example keeps the ledger and a delivery table in one in-memory SQLite database. It uses a zero opening balance through position 40. The artificial weekdays make the allocation visible without depending on a machine time zone.

The test delivers 43 before 41 and repeats 41. The history view removes only identical copies. For each position in order, the reader checks that there is exactly one distinct history row and that its fields agree with the original. It stops at the first gap. An inconsistent row in the prefix raises an error. This comparison assumes the example still retains the full ledger. For a large installation, perform that comparison when certifying a new prefix and save its proof alongside the immutable snapshot reference.

The query combines the verified prefix with the remaining ledger rows using UNION ALL. There is no overlap by construction. Using a distinct union of just the amounts could erase two legitimate changes of equal value. The result groups by currency and effective day after selecting the source. At position 45, a separate EUR row appears. Repeating a report through 44 still returns the same two USD rows. Tenant B reuses position 41 and contributes only to its own report.

The last checks force failures. Requesting position 46 detects an incomplete ledger. Delivering a second version of 42 blocks certification. Removing the good version leaves just one incorrect row, which fails the payload comparison. Counting copies alone would miss that last case. These are local correctness tests for the proposed protocol. Production readers still need a consistent pair of source views, retention guarantees and a policy for replacing an invalid snapshot.

## Recovery rules

The Launch job is an example of tenant-specific work. It inspects a per-table error list. It does not publish a ledger cutoff.

Source `rocketflare-launch/apps/web/src/plugins/analytics/jobs/refresh-facts.ts:25`

```ts
export async function refreshFactsForTenant(
  job: JobOf<typeof ANALYTICS_REFRESH_FACTS_JOB>,
  { db, logger }: JobCtx
): Promise<void> {
  const { tenantId, table } = job.payload
  if (table) {
    const result = await refreshFactTable(db, table, { tenantId, logger })
    if (result.errors.length > 0) throw new Error(result.errors[0]?.error ?? 'fact refresh failed')
    return
  }
```

Cache the combined answer by tenant, access policy, report version, effective interval, time zone, currency, generation, W and H. Include every requested dimension and filter. A new live change advances H even when the historical generation stays fixed.

Keep generations immutable while queries use them. Include the generation in cache keys. Publish a repaired generation after replay and retain the prior generation until readers finish. If a source has gaps by design, compare with a manifest of committed identifiers. Do not wait forever for unused sequence numbers. Block cleanup until a replay drill succeeds. Launch demonstrates a tenant-specific refresh job. The generation protocol here is a proposed extension.

## Continue

[Product guide](README.md) · [All repositories](../README.md) · [Next chapter](09-operations.md)
