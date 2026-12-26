# Acceptance tests and release gates

Run offline checks before provisioning resources. From src.CubeBasin, run the following command with a trusted copy of the source and Node.js 26. The optional argument overrides the source root.

```mermaid
flowchart TD
    N0["Local fixtures"] --> N1["Worker contract"] --> N2["Isolated cloud rehearsal"] --> N3["Release decision"]
```

```sh
node verify.mjs /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin
```

The probe executes the actual migration in an in-memory SQLite database. It loads the validation module and extracts pure proxy helpers without the network driver. It checks grouping, tenant samples, duplicate acceptance, invalid batch indexing, timestamp fallback, missing group projection, quoting, missing parameters, pagination and column order. It does not start a Worker.


Source `basin-cube/workers/app/test/checks.ts:15`

```ts
let mf: Miniflare | undefined
if (TEST_URL) {
  console.log(`Worker at ${TEST_URL}\n`)
  // A Worker that accepts the connection but never answers fails the check instead of hanging the task.
  request = (path, init) => fetch(new URL(path, TEST_URL), { ...asOrg(init), signal: AbortSignal.timeout(30_000) })
} else {
  mf = new Miniflare({ modules: true, script: 'export default { fetch() { return new Response("ok") } }', d1Databases: ['DB'] })
```


Source `basin-cube/workers/app/test/checks.ts:39`

```ts
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${label}  [HTTP ${res.status}]`)
  console.log('      ', JSON.stringify(rows ?? body).slice(0, 300))
}

await q('1 totals (tenant filter keeps org-b out)', { measures: ['Bookings.count', 'Bookings.revenue'] },
  (d) => d.length === 1 && Number(d[0]['Bookings.count']) === 4 && Number(d[0]['Bookings.revenue']) === 1800)
await q('2 group by coach', { measures: ['Bookings.revenue'], dimensions: ['Bookings.coach'], order: { 'Bookings.coach': 'asc' } },
```

The upstream booking harness uses a local Miniflare database when TEST_URL is absent. With TEST_URL it targets a running Worker. Its checks cover totals, groups, equality filtering, weekly buckets, a date range, metadata status and tool discovery. The last check searches for discover and load in the response text. It does not execute the tools.


Source `rocketflare-plugins/plugins/analytics/src/testing.ts:15`

```ts
export interface CubeIsolationCase {
  /** The cube's `name`, which is what the coverage assertion matches on. */
  cube: string
  /** Rows for this cube's table, for ONE of the two seeded tenants. */
  seed?: (db: Database, ctx: { tenantId: string; userId: string }) => Promise<void>
  /** A `POST /cubejs-api/v1/load` query body. */
  query: unknown
```

## Proposed release gates

| Test | Input | Required evidence |
|---|---|---|
| Tenant separation | Same query for A, B, A with warm cache | Only the correct sentinel each time |
| Revocation | Remove access after a successful load | No cached rows, metadata or layout |
| Tool parity | Repeat through web and tool clients | Same member list and totals |
| Malformed batch | One invalid event among valid ones | No send and indexed errors |
| Replay | Duplicate identifier and changed payload | One fact and one conflict record |
| Late data | Skip position 42 then deliver it | Stable total as cutoff advances |
| Schema change | Old and new event versions together | Known mapping or quarantine |
| Outage | Remove history dependency in a test | Explicit incomplete state and intact live card |
| Cost | Same dashboard cold and warm | Scan totals, age and budget decision |
| Deletion | Remove a test identity | Verify table, cache, exports and recovery policy |



```mermaid
flowchart TD
    N0["Inject failure"] --> N1["Observe state"] --> N2["Replay"] --> N3["Compare totals"]
```

**Key insight.** Passing the seven booking checks says nothing about the deployed Iceberg sink. Rehearse in an isolated account with synthetic tenants. Confirm the stream has no untrusted write path. Send a canary, observe its row in the intended namespace, compare direct and semantic results, then verify a dashboard and a tool call. Record the resolved dependency versions and report generation.

Release only after rollback can restore the prior reader without losing pending changes. During a rollback keep the writer compatible with both schemas. Retain the minimum replay window approved for the product. Avoid running deployment or teardown tasks as part of a documentation build.

## Continue

[Product guide](README.md) · [All repositories](../README.md) · [Next chapter](11-contributions.md)
