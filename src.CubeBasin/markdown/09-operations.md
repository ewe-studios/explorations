# Measure freshness and control query cost

A fast chart can be stale. Measure visibility at the table and the customer response separately. Use a controlled event with a known identifier and record the first successful observation at each stage.

```mermaid
flowchart TD
    N0["Event clock"] --> N1["Receipt clock"] --> N2["Table visibility"] --> N3["Cached response"]
```


Source `icelight/workers/query-api/src/index.ts:33`

```ts
  cubes: [eventsCube],
  cache: {
    providerFactory: (kv) => new CloudflareKVProvider(kv),
    defaultTtlMs: 3600000, // 60 minutes
    keyPrefix: 'drizzle-cube:',
    includeSecurityContext: true,
  },
```


Source `icelight/workers/query-api/src/cache/cloudflare-kv-provider.ts:83`

```ts
  async set<T>(key: string, value: T, ttlMs?: number): Promise<void> {
    const ttl = ttlMs ?? this.defaultTtlMs
    // KV requires TTL in seconds, minimum 60
    const ttlSeconds = Math.max(60, Math.ceil(ttl / 1000))

    const entry: KVCacheEntry<T> = {
      value,
```

The query application asks for a default cache lifetime of 3600000 milliseconds when its key-value binding is present. The provider stores the cache time and lifetime with the value. Its storage expiration uses whole seconds with a minimum of 60. Reads check the remaining lifetime independently. The proxy removes the cache bypass header for anonymous deployments in `icelight/workers/query-api/src/query/protection.ts:53`.

## Separate demo and product traffic

The Icelight configuration in `icelight/workers/query-api/wrangler.jsonc:49` requests a daily 02:00 run in Coordinated Universal Time. The [scheduled handler](../icelight/markdown/06-query-api.md) generates sample traffic and attempts to reset the built-in dashboard by fixed identifier. Inspect actual triggers and disable the demo job before accepting customer events.

## Diagnose a missing row

| Observation | First check | Next action |
|---|---|---|
| Send failed | Binding, body size, credentials | Retain pending record |
| Accepted but missing from table | Stream, pipeline, sink, warehouse | Compare message identifiers and schema errors |
| Present in table but missing from cube | Date, scope, model version | Inspect compiled predicate in an authorized test |
| Present in uncached cube only | Key and entry age | Invalidate affected generation |
| Returned to wrong user | Identity and cache scope | Stop serving affected data and invalidate entries |



```mermaid
flowchart TD
    N0["Project scope"] --> N1["Event interval"] --> N2["Ingest margin"] --> N3["Scan metrics"]
```

**Key insight.** Including an empty security context in a cache key creates no tenant separation. Key by verified tenant, visibility policy, model revision, source, report generation and normalized query. Include time zone and range. Split cache budgets for live and historical cards. Keep a last-known-good result only with a visible timestamp.


Source `houston/shared/signals.ts:38`

```ts
export function scopeBounds(projectIds: readonly string[], window: { from: number; to: number }, now: number): Bound[] {
  const { from, to } = window
  const b: Bound[] = [
    { column: 'project_id', op: 'in', value: [...projectIds] },
    { column: 'ts', op: 'gte', value: from },
    { column: 'ts', op: 'lt', value: to },
    { column: '__ingest_ts', op: 'gte', value: from - INGEST_MARGIN.beforeMs },
```

## Bound the scan without changing the question

Houston constrains project identifiers and event time. It also bounds ingestion time with a ten-minute early allowance and a one-hour late allowance. For a completed 10:00 to 11:00 window, the extra range starts at 09:50. It ends before 12:00 when that bound is in the past. A replay at 15:00 falls outside it. See `houston/shared/signals.ts:29`. Measure your own arrival distribution. Run a wider reconciliation query after backfills.

Log source, policy revision, duration, cache outcome, row count, bytes scanned and files scanned when available. Avoid raw credentials and event properties. Compare equal time windows on cold and warm runs. Track scan cost per dashboard refresh. Precompute frequent breakdowns only after measuring which queries dominate. Read the [Basin SQL guide](https://developers.cloudflare.com/basin/sql/) before assuming support for a dialect feature.

For agent or dashboard usage, the local library registers an events route only when a sink is enabled. The registry bounds concurrent dispatch and sink calls. See `drizzle-cube/src/adapters/hono/index.ts:275` and `drizzle-cube/src/server/usage-events/registry.ts:13`. Keep this optional telemetry separate from the durable payment ledger.

## Continue

[Product guide](README.md) · [All repositories](../README.md) · [Next chapter](10-verification.md)
