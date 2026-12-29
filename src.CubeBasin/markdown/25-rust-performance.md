# Rust 3. Prove performance and compatibility

A compiler that takes half as long can leave the dashboard almost unchanged. Suppose an uncached query spends 4 ms planning, 90 ms waiting on storage and 6 ms doing everything else. Reducing planning to 2 ms moves the total from 100 to 98 ms. One extra upstream call could erase the gain. These are illustrative numbers. Use the following procedure to measure the real effect.

## Compare the same work

Build a baseline from the source revisions recorded in the repository review records. Pin both sets of dependencies, the model definitions, fixture version, compatibility date, deployment region mix and observability settings. Save the build options, compressed deployment size and tool versions with the run. Compare optimized deployments. Keep the unoptimized local smoke build for debugging only.

Use the same frontend and replay the same valid application queries through each implementation. Set up isolated credentials and namespaces. Copy equivalent data into separate D1 test databases. For historical reads, use an immutable test dataset and record its version. If the backend cannot select a fixed snapshot, pause test writes and confirm that both readers see identical inputs. A changing Iceberg table can manufacture mismatches.

```mermaid
flowchart TD
 A[Recorded input and verified scope] --> B[Original Worker]
 A --> C[Rust candidate]
 B --> D[Compare status and typed results]
 C --> D
 D --> E{Equivalent?}
 E -->|No| F[Keep original and diagnose]
 E -->|Yes| G[Compare latency cost and freshness]
```

Capture the original result before normalizing anything. Compare status, content type, pagination, field names, nulls, numerical representation, time zone, column order, count, diagnostics and permissions. Sort rows only if the endpoint promises no order. Never sort away a broken page boundary. Compare exact integers for cents. For approximate floating-point measures, define an error budget per measure and show the maximum observed deviation. Generated request IDs may differ. A user ID, source position or warehouse name may not.

## What the local trial established

The documented Worker compiled for Wasm. The local runtime returned the expected D1 aggregates for the five storefront report shapes and rejected an unsupported filter for each test store. A separate Wrangler development run returned five orders, seven units and 11500 cents over HTTP. The smoke bundle built with worker-build 0.8.7 in release mode with the optional optimization pass disabled contained a 386,207-byte Wasm file and a 23,469-byte JavaScript entry file on this machine. These are uncompressed file sizes for the limited sample. They cannot predict the size of the complete compiler.

The controlled trial did not measure production CPU, cold starts, tail latency, remote scans or throughput. The historical transport in the original JavaScript harness uses a fixed reply. A fast response from that harness cannot establish performance for an Iceberg query.

## Start with deterministic release checks

```sh
node verify.mjs
node shop/run.mjs
node reconcile.mjs
node contracts.mjs
python3 check_rust_guide.py
```

These run from `src.CubeBasin`. The original Worker checks need the trusted source checkouts. The Rust listing and shop fixture can run independently. The JavaScript and Rust runs share the printed storefront requests and expected business answers. They are complementary tests. The example has no implementation of the full event, metadata or tool routes.

| Workload | Exact observation | Failure that blocks rollout |
|---|---|---|
| Bookings | Organization A has four rows and 1800, B has one and 9999, then A returns four again | Cross-tenant reuse, stale client state or missing scope |
| Storefront | Five orders, seven units, 11500 net cents, two categories | Counting six orders after regrouping or subtracting a refund twice |
| Checkout | Five payments in seven mature attempts, one still pending | Turning a recovered attempt into a lost sale |
| Customer success | Four eligible orders, three cases, two affected, one unresolved | A join drops orders without contact |
| Retention | One repeat, two single, one pending | An immature buyer enters the denominator |
| Ingest | Invalid batch makes zero sends, a repeated valid message reaches the capture sink twice | Partial write, unexpected deduplication or changed projection |
| History | Correct SQL literals, nested JSON, schema order and skip count | Wrong value, missing column or a changed time bucket |
| Advanced modes | Repeated steps, shared dimensions, nested filters and multi-period cohorts | Cross-fact multiplication or a silently ignored branch |
| Layout and tools | A saved dashboard reloads, a revoked user cannot read it, a permitted tool asks the same scoped question | The UI succeeds only by bypassing the new backend |
| Combined ledger | Positions 41 through 44 total 1400 despite a gap and a replay | Advancing coverage across the gap, mixing currencies or accepting a conflicting payload |

Run a maliciously malformed or excessive input only as an isolated negative fixture. Verify bounded work and a controlled error, including when storage is unavailable. Use synthetic data for the comparison. A shadow request must not create a real order, publish an event, reset a dashboard, send a digest or promote a default. Even the first default-dashboard read can create state. Replay mutations against disposable databases and a recording sink.

## Keep cache behavior comparable

Reuse the original sequence. Resolve the scope, validate the query, derive a cache identity, then look up the entry. Cache a successful result only according to its policy. A permission change must take effect even while data remains cached. Isolate the candidate cache namespace during comparison so a hit cannot come from the baseline.

Source `drizzle-cube/src/server/compiler.ts:494`

```ts
  private cubeSetCacheKey(setId: string): string {
    const setGeneration = this.cubeSets.get(setId)?.generation ?? 0
    return `${setId}:${this.baseGeneration}.${setGeneration}`
  }
```

The local compiler keys cube-set changes with the base and overlay generations. Include equivalent generations in the Rust key. Also bind the model revision across deployments, effective tenant and role scope, policy version, source and warehouse, resolved time window, zone, ordered query fields, pagination, result format and relevant historical generation. Use a canonical typed representation. Preserve order where it has meaning. Never put raw credentials into a cache key.

Source `drizzle-cube/src/server/execution/query-result-cache.ts:49`

```ts
    // skipCache is max-age 0, which is always the smaller value
    const requestedMaxAgeMs = options?.maxAgeMs
    const maxAgeMs = options?.skipCache
      ? 0
      : requestedMaxAgeMs !== undefined && Number.isFinite(requestedMaxAgeMs) && requestedMaxAgeMs >= 0
        ? requestedMaxAgeMs
        : undefined

    // max-age 0 requested - emit a bypass event (miss) and skip the lookup
    if (maxAgeMs === 0) {
      this.cacheConfig.onCacheEvent?.({
        type: 'miss',
        key: cacheKey,
        durationMs: 0
      })
      return undefined
```

The local library interprets a zero maximum age as a lookup bypass. It can still store the fresh result. A positive maximum age requires evidence of the entry’s age. Icelight configures an hour by default when its cache is active. Keep milliseconds in the application and convert once at the KV boundary. An accidental factor of 1,000 can resemble a remarkable performance gain until someone notices the stale data.

Source `icelight/workers/query-api/src/query/protection.ts:59`

```ts
export function withoutAnonymousCacheBypass(request: Request, env: ProtectionEnv): Request {
  if (env.API_TOKEN || !request.headers.has('X-Cache-Control')) {
    return request;
  }
  const stripped = new Request(request);
  stripped.headers.delete('X-Cache-Control');
  return stripped;
}
```

The provider rounds up to whole seconds and enforces a 60-second minimum when writing. Its entry still stores the requested TTL in milliseconds. For example, a 10-second logical lifetime can leave a physical key present for a minute. Match the read-side expiry check or a test that merely counts KV hits will miss stale results.

Source `icelight/workers/query-api/src/cache/cloudflare-kv-provider.ts:86`

```ts
    const ttlSeconds = Math.max(60, Math.ceil(ttl / 1000))

    const entry: KVCacheEntry<T> = {
      value,
      cachedAt: Date.now(),
      ttlMs: ttl
    }

    await this.kv.put(key, JSON.stringify(entry), {
      expirationTtl: ttlSeconds
    })
```

An anonymous request with a no-cache header is an important test. Count actual upstream calls rather than trusting a UI refresh indicator. On cache read failure execute the authorized query if the service budget permits. On cache write failure preserve the successful answer and record the failure. Limit simultaneous misses for the same scope. In-memory coordination helps only within a single isolate. A distributed coordinator introduces another dependency and must justify its latency.

## Measure where the time went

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

Instrument both versions with a common request identifier. Collect client elapsed time, Worker CPU, wall time, cache outcome, D1 query count, rows read and written when available, Basin calls, bytes and files scanned, response bytes and the newest verified data coverage. The source uses optional scan fields. Missing measurements are unknown. Do not record them as zero. Use platform telemetry for CPU. Time around an awaited fetch includes waiting and cannot measure CPU alone.

```mermaid
flowchart LR
 A[Client request] --> B[Parse and validate]
 B --> C[Cache lookup]
 C -->|Hit| D[Encode result]
 C -->|Miss| E[Plan and emit]
 E --> F[Wait for D1 or Basin]
 F --> G[Decode result]
 G --> D
 D --> H[Client receives last byte]
```

Benchmark at least these independent scenarios. Choose traffic levels from the product’s measured demand. If no production baseline exists, start with a single client and increase controlled concurrency in a test environment until queues or rate limits show up. Stop at the agreed resource budget.

| Scenario | Inputs to vary | Diagnostic metric |
|---|---|---|
| Startup | Fresh isolate versus reused isolate | Initialization CPU, first response, compressed artifact bytes |
| Tiny D1 report | Total, grouping, selection, narrow and wide periods | CPU, database calls, scanned rows |
| Many groups | SKU, day, store and high-cardinality dimensions | Peak memory, encode time, result bytes |
| Cache | Cold, warm, expired, policy changed, simultaneous misses | Hit rate, storage calls per accepted request |
| Basin | Same projected columns and date predicates on identical files | Time to final row and bytes scanned |
| Events | One event, typical batch, just below and above both body limits | Valid events per second, peak memory, rejection cost |
| Reporting UI | Full dashboard with several cards and tool discovery | Time to first useful card and all cards complete |
| Failure | Storage timeout, throttling, missing binding and cancelled client | Error rate, wasted calls and recovery time |

Use an open arrival schedule for sustained traffic so a slow backend cannot improve its numbers simply by receiving fewer requests. Record scheduled start, actual send and completion. Keep errors and timeouts in the report. Run alternating baseline and candidate blocks under matching conditions. Repeat blocks and report per-scenario p50, p95 and p99, throughput, failures and sample counts. Never average the p95 values of individual machines. Merge comparable samples or compatible histograms. Separate cold starts from warm requests.

## Make the performance decision explicit

For each scenario and region calculate the candidate p95 divided by baseline p95. A ratio of 1.00 means equal measured p95. Compare p99 separately. For example, 103 ms against 100 ms gives 1.03. That is a measured three percent slowdown even if the candidate uses less CPU. Discuss acceptable measurement uncertainty before running the test. A strict same-or-better claim requires evidence for a ratio no greater than one. If the range of plausible results crosses one, report uncertainty and collect more samples. Use paired blocks to estimate uncertainty rather than treating successive requests to the same warm isolate as independent.

| Release record | Original | Rust | Decision |
|---|---|---|---|
| Typed result, scope and failure parity | Capture per release | Compare all routes | Any unexplained difference blocks the affected route |
| p95 and p99 by workload | Unmeasured here | Unmeasured here | No performance claim yet |
| CPU and memory at equal throughput | Unmeasured here | Unmeasured here | Check headroom and tail behavior |
| D1 work, Basin scans and subrequests | Unmeasured here | Unmeasured here | Investigate any additional work |
| Delay to verified historical coverage | Unmeasured here | Unmeasured here | Prevent latency gains from serving older data |

Optimize the bottleneck the measurements identify. If parsing dominates, borrow input temporarily and avoid constructing two JSON trees. If the JS boundary dominates, transfer one validated batch or one result vector per call. If D1 dominates, compare query plans and indexes. If Basin dominates, compare projected columns, time pruning and scans before changing the Rust allocator. If memory peaks during packaging or serialization, remove unnecessary features and bound the number of active card queries. An unbounded collection of futures can exhaust memory even on a single thread.

## Switch one capability at a time

1. Route only the five shop reads to a private candidate. Keep the original writer authoritative. Reconcile daily totals and error shapes.
2. Add metadata, arbitrary validated loads, comparisons and advanced modes in capability groups. Keep unsupported groups on the working host. Verify one saved dashboard across versions.
3. Migrate historical reads with independent caches and an explicit query budget. Compare query and scan evidence against fixed inputs. Disable shadow traffic after the test.
4. Move dashboard writes and event delivery separately. Drain outstanding work, preserve stable IDs and maintain one active writer per operation. Keep schema changes readable by both versions.
5. Move scheduled jobs only after proving idempotency. Prevent both schedules from running during the switch. Test a partial refresh and restore the previous generation.
6. On a regression, restore the earlier routing for that capability, switch cache namespace, reconcile already accepted writes and verify the same sentinel report. A rollback does not undo accepted pipeline records.

[Previous — Runtime](24-rust-cloud.md) · [Rust overview and compiled example](../rust-revision.md) · [Course map](README.md)
