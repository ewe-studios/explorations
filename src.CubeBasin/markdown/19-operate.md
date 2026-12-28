# 6. Operate the system and prove the answers

A dashboard says 1,800. A customer expects 1,700 after a refund. The database is available and every request returned successfully. Where do you look first? Start with the definition. The booking cube sums amounts. A refund in a different service cannot change that calculation by itself.

## Establish a release sequence

Use one disposable environment and synthetic data before connecting a customer. The order below is an integration plan for the pinned implementations. Check the actual deployment configuration and credentials in that environment. The local course proves handler behavior and arithmetic. It does not provision cloud services.

1. **Write the report definition.** State the owner, business question, unit, grain, eligible population, time zone, freshness target and response when data is missing. Include an example that would make the definition fail.
2. **Prove the live source.** Apply the booking migration locally. Run the first two lessons. Replace the demo organization selector with authenticated membership before any public trial.
3. **Prepare historical storage.** Identify the target account, bucket, catalog, namespace and table. Verify the Pipeline stream and sink point to that table. Record the physical identifiers returned by provisioning. See the [setup walkthrough](../icelight/markdown/11-setup.md) for the steps whose return values need separate checks.
4. **Connect the writer.** Verify the pipeline binding and its write authorization. Send one synthetic message and locate its exact ID in the intended environment. Repeat with the wrong credential and prove that no event arrived.
5. **Connect the reader.** Check the account and warehouse mapping, schema and read credential. Use a bounded raw query as an operator, then compare with an equivalent named measure on a controlled dataset. Record differences in nulls and dates.
6. **Enable presentation.** Add saved dashboards, limited tool access and caching separately. Repeat the original fixture checks after enabling each. Compare warm and cold reads.
7. **Release in stages.** Start with an internal audience. Run new reports alongside the old ones for a complete business interval. Investigate differences before switching defaults. Keep the previous report version available for rollback.

Source `icelight/workers/event-ingest/src/handler.ts:80`

```ts
    "*",
    authMiddleware((c) => ({
      enabled: c.env?.AUTH_ENABLED === "true",
      token: c.env?.AUTH_TOKEN,
    })),
  );
```

Do not conflate the credentials. The ingest middleware uses `AUTH_ENABLED` and `AUTH_TOKEN`. The query API checks `API_TOKEN` when configured. The query service separately uses `CF_API_TOKEN` to contact the storage service. Exposing that last credential to a browser would hand the browser the service’s authority. Keep configuration values out of screenshots, exported layouts and application logs.

Source `icelight/workers/query-api/src/query/basin-sql.ts:78`

```ts
  const bucketName = bucketFromWarehouse(config.warehouseName);
  // Accept a bare bucket name too (bucket names cannot contain underscores)
  const warehouse = config.warehouseName.includes('_')
    ? config.warehouseName
    : `${config.accountId}_${config.warehouseName}`;
  const url = `https://api.sql.cloudflarestorage.com/api/v1/accounts/${config.accountId}/basin-sql/query/${bucketName}`;
  const start = Date.now();

  try {
    const response = await fetch(url, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${config.apiToken}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ warehouse, query: sql }),
    });
```

The SQL client accepts a bare bucket or a warehouse with an account prefix. For the simulated account `acct` and bucket `sales`, the request body contains `acct_sales`. If a lookup fails, inspect the derived warehouse and bucket separately. Verify the account, namespace and table before changing a cube definition.

```mermaid
flowchart TD
 A[Known test message] --> B{Accepted by ingest?}
 B -->|No| C[Check credentials and payload]
 B -->|Yes| D{Exact ID in table?}
 D -->|No| E[Check stream and sink and commit]
 D -->|Yes| F{Right result in fresh query?}
 F -->|No| G[Check model filters and data types]
 F -->|Yes| H[Inspect cache and presentation]
```

## Diagnose a stale number

A five-second-old response can contain an hour-old answer. Record when the business action happened, when the service received it, when it became visible in history, when the report was computed and when the user viewed it. Use the most recent confirmed coverage for the whole report. A single late test event cannot certify that every earlier delivery arrived.

Source `icelight/workers/query-api/src/index.ts:32`

```ts
const queryApp = createQueryApp({
  cubes: [eventsCube],
  cache: {
    providerFactory: (kv) => new CloudflareKVProvider(kv),
    defaultTtlMs: 3600000, // 60 minutes
    keyPrefix: 'drizzle-cube:',
    includeSecurityContext: true,
  },
});
```

With the optional cache binding, the configured default lifetime is 3,600,000 milliseconds, or one hour. That is a storage setting. It cannot promise that an event will be visible within an hour. An anonymous refresh header may also be stripped. Use a controlled uncached comparison through an authorized path and inspect whether the backend was actually called.

| Symptom | First separation test | Likely next action |
|---|---|---|
| Booking screen shows the large demo sample | Inspect the organization selection | Verify the request context and fixture |
| Ingest reports success, event missing | Search by exact message ID in the correct table | Check the binding, sink and committed version |
| Raw row exists, revenue is zero | Inspect event name, JSON path, value type and currency | Check configuration and generated SQL |
| API looks right, chart looks wrong | Compare the returned rows with the displayed series | Inspect grouping, sorting, time zone and obsolete responses |
| Warm result crosses customers | Repeat A, B, A with unmistakable values | Disable affected reads, isolate the cache and investigate exposure |
| Report suddenly scans much more data | Compare date predicates and files scanned | Narrow the window or use a verified summary |
| One tenant’s totals freeze | Inspect the refresh result for that tenant and table | Repair the failing job before advancing coverage |

## Control cost without changing the question

Measure cost against one stable scenario. Use the same dataset, time range, permissions and output. Run a cold query and a warm query separately. Compare a one-day query to a full-history query only after accounting for the different input sizes. A small response can require a large scan. A row limit alone cannot tell you how much work the engine did.

Source `icelight/workers/query-api/src/query/basin-sql.ts:127`

```ts
    const rows = result.result?.rows || [];

    return {
      success: true,
      data: rows,
      meta: {
        columns,
        rowCount: rows.length,
        executionTime: Date.now() - start,
        metrics: {
          bytesScanned: result.result?.metrics?.bytes_scanned,
          filesScanned: result.result?.metrics?.files_scanned,
        },
      },
    };
```

The client reads optional scan metrics. Missing metrics should appear as unknown. Suppose one uncached query scans 50 MB. Ten viewers refreshing six times per hour for eight hours can issue 480 reads, or 24,000 MB at that scan size. If measured cache behavior avoids 75 percent of those reads, 120 reach the engine and scan about 6,000 MB. This is a workload estimate using invented inputs. It says nothing about provider pricing.

If repeated queries dominate, cache within the right authorization scope and freshness limit. If long time ranges dominate, build a daily summary with the dimensions people actually filter by. Counts of bookings and signed amount changes can be added across disjoint days. Distinct people cannot generally be added across days. Preserve the underlying identities or use an explicitly chosen distinct-count method. For averages store sums and counts. Rebuild affected days after late corrections.

## Combine history with live changes only when the facts match

The historical event count and live booking count do not belong in one sum. To produce an up-to-date adjusted booked value, first create an ordered ledger of immutable changes for each tenant and currency. Publish the changes to history with stable identifiers. Certify a complete prefix of the ledger. Then read the remaining changes from the live source.

```mermaid
flowchart LR
 A[Fixed report generation] --> B[Verified history through W]
 A --> C[Live changes after W through H]
 B --> D[Combine disjoint changes]
 C --> D
 D --> E[Group by currency and effective date]
```

Run `node reconcile.mjs` from `src.CubeBasin`. Positions 41 through 44 carry +500, +700, +300 and −100. Position 43 arrives before 42. With a zero opening balance through 40, the certified prefix stops at 41. History contributes 500 and the live tail contributes 900. When 42 arrives the prefix can move to 43. History now contributes 1,500 and the tail contributes −100. Both versions total 1,400.

If you had used the largest observed position as proof of completeness, you would have missed 700. If you summed all historical and all live rows you would count some changes twice. If a correction belongs to Monday but arrives on Wednesday, choose the report day from the effective date and choose the store from the position. Keep the previous certified generation available until the replacement passes its checks.

A refresh job elsewhere in the collection demonstrates how a tenant-specific task detects a failed table even when the refresh call returns. That pattern helps run a materialized report. It does not certify the ledger prefix on its own.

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
  const summary = await refreshAllFactTables(db, { tenantId, logger })
  if (summary.failed > 0) {
    throw new Error(`fact refresh failed for ${summary.failed} table(s) in tenant ${tenantId}`)
  }
```

## Capstone for a real product

Write a one-page specification for a coaching report. Include **Booked value**, **Checkout completion**, **Day-one return** and **Data status**. For each card provide a plain-language question, an owner, a source, a calculation and a failing test. Hand this checklist to someone who did not build the report.

| Challenge | Evidence required before release |
|---|---|
| Explain the 1,800 | Identify the four authorized rows and reproduce the two coach totals |
| Explain the 40 percent | Identify Ada and Chi, and explain the exclusions by attempt and time |
| Defend the retention number | Show which users qualify for classic versus rolling retention |
| Demonstrate isolation | Show separate customer values, rejection after revocation and safe exports |
| Prove freshness | Locate a new test ID and report the last complete interval |
| Survive a replay | Duplicate a delivery, delay a position and show the invariant total |
| Recover from a bad release | Restore the prior report version without losing raw evidence or broadening access |

When that works, change the domain. For a subscription product substitute trial start, activation and renewal. For an API platform use request, successful response and verified billable unit. For a marketplace separate order, fulfillment and settlement. Keep the method. Define one row, identify the authoritative producer, prove the smallest example, and only then automate the report.

[Full reconciliation protocol](08-live-history.md) · [Operations guide](09-operations.md) · [Release checks](10-verification.md) · [Driver comparison](13-engine-parity.md)

[Previous lesson](18-ship.md) · [Course map](README.md) · [All repositories](../README.md)
