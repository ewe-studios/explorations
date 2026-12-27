# What the seven checks establish

The same test program can execute a local application or send requests to a running Worker. This lets a maintainer distinguish model failures from deployment failures.

## Prepare independent test populations

Source `basin-cube/workers/app/migrations/0001_bookings.sql:11`

```sql
-- Fixed rows the checks in check.ts expect: org-a has 4 bookings worth 1800 from 1 Oct 2026; org-b must never show up for org-a.
INSERT INTO bookings VALUES
  (1, 'org-a', 'Remy', 500, 1790812800),
  (2, 'org-a', 'Remy', 700, 1790899200),
  (3, 'org-a', 'Nok', 300, 1790985600),
  (4, 'org-a', 'Nok', 300, 1791590400),
  (5, 'org-b', 'Other', 9999, 1790812800);
```

Four rows belong to org-a. Their total is 1800. One row belongs to org-b with a conspicuous amount of 9999. A third population belongs to remy. The migration generates those extra rows for interactive exploration.

Source `basin-cube/workers/app/migrations/0001_bookings.sql:19`

```sql
-- 400 demo bookings for org remy, spread over 180 days from 25 Apr 2026. Deterministic, so every reset gives the same data.
WITH RECURSIVE n(i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 400)
INSERT INTO bookings (id, org_id, coach, amount, booked_at)
SELECT 1000 + i, 'remy',
  CASE i % 4 WHEN 0 THEN 'Remy' WHEN 1 THEN 'Nok' WHEN 2 THEN 'Ploy' ELSE 'Ben' END,
  (i * 37 % 9 + 3) * 100,
  1777075200 + (i * 7919 % 180) * 86400 + (i % 12 + 7) * 3600
FROM n;
```

A change in the org-a result can signal a broken seed, a missing predicate or a stale result. Check the organization counts in the database before drawing a conclusion. In particular, adding the two fixture totals gives 11799. A completely unfiltered database also contains remy. The value 11799 is a useful two-tenant counterexample. It is not the expected sum of the full migration.

```mermaid
flowchart TD
    A["Read TEST_URL"] --> B{"URL present"}
    B -->|yes| C["Fetch a running deployment"]
    B -->|no| D["Create Miniflare D1"]
    D --> E["Apply the fixture migration"]
    E --> F["Construct app with local database"]
    C --> G["Issue the same requests"]
    F --> G
```

## Select the transport

Source `basin-cube/workers/app/test/checks.ts:8`

```ts
const TEST_URL = process.env.TEST_URL
const ORG = 'org-a'

// Every request asks as org-a; check 1 confirms org-b's row stays out.
const asOrg = (init: RequestInit = {}): RequestInit => ({ ...init, headers: { ...init.headers, [ORG_HEADER]: ORG } })

let request: (path: string, init?: RequestInit) => Promise<Response>
```

The harness fixes the organization for every request. The asOrg helper adds its own organization field after spreading the supplied headers. A test cannot change the effective organization by passing a different value in that helper’s input. The supplementary contract suite has a separate path for testing A, B and A again.

Source `basin-cube/workers/app/test/checks.ts:16`

```ts
if (TEST_URL) {
  console.log(`Worker at ${TEST_URL}\n`)
  // A Worker that accepts the connection but never answers fails the check instead of hanging the task.
  request = (path, init) => fetch(new URL(path, TEST_URL), { ...asOrg(init), signal: AbortSignal.timeout(30_000) })
} else {
  mf = new Miniflare({ modules: true, script: 'export default { fetch() { return new Response("ok") } }', d1Databases: ['DB'] })
```

When TEST_URL exists, the harness constructs a full address for each path. A thirty-second abort protects against a Worker that accepts a request and never answers. This branch uses existing data. It does not seed the remote database. A deployed application with legitimate new bookings can therefore fail the fixture checks. Use a separate test environment for deterministic comparisons.

Source `basin-cube/workers/app/test/checks.ts:22`

```ts
  const d1 = await mf.getD1Database('DB')
  // One statement per `;` at a line end, comment lines dropped.
  const sql = readFileSync('migrations/0001_bookings.sql', 'utf8').split('\n').filter((l) => !l.startsWith('--')).join('\n')
  for (const stmt of sql.split(/;\s*$/m).map((s) => s.trim()).filter(Boolean)) await d1.prepare(stmt).run()
  const app = createApp(d1)
  console.log('In Node against Miniflare D1\n')
  request = async (path, init) => app.request(path, asOrg(init))
}
```

The other branch starts Miniflare and retrieves DB. It reads the migration from the application directory. It removes whole lines that start with the SQL comment marker. It then splits statements at semicolons followed by whitespace and a line boundary. The loop executes each nonempty statement separately. The migration and the test must agree on this limited parsing convention. A multiline string or a trigger body may need a different migration runner.

## Decode a response

Source `basin-cube/workers/app/test/checks.ts:31`

```ts
let pass = 0, fail = 0
async function q(label: string, query: unknown, check: (data: any[]) => boolean) {
  const res = await request('/cubejs-api/v1/load', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ query }) })
  const body: any = await res.json().catch(() => ({}))
  // drizzle-cube answers in the multi-result shape: { queryType, results: [{ data }] }
  const rows = body.data ?? body.results?.[0]?.data
  const ok = res.status === 200 && Array.isArray(rows) && check(rows)
  ok ? pass++ : fail++
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${label}  [HTTP ${res.status}]`)
  console.log('      ', JSON.stringify(rows ?? body).slice(0, 300))
```

The helper serializes a query inside an outer object and asks for structured data. Failed decoding becomes an empty object. It accepts data at the top level or inside the first element of results. It checks for status 200, an actual array and a successful assertion callback. This order keeps a transport error from appearing as an empty successful result.

The helper logs only a prefix of the result. Use a small fixture when debugging an unexpected value. Record the original query alongside the observation. Avoid printing raw customer records when diagnosing an access issue.

```mermaid
flowchart TD
    R["Response"] --> S{"200 and array"}
    S -->|no| F["Count failure"]
    S -->|yes| A{"Fixture assertion holds"}
    A -->|no| F
    A -->|yes| P["Count pass"]
    P --> D["Dispose local database if present"]
    F --> D
    D --> E["Exit with aggregate status"]
```

## Reconstruct each answer

Source `basin-cube/workers/app/test/checks.ts:43`

```ts
await q('1 totals (tenant filter keeps org-b out)', { measures: ['Bookings.count', 'Bookings.revenue'] },
  (d) => d.length === 1 && Number(d[0]['Bookings.count']) === 4 && Number(d[0]['Bookings.revenue']) === 1800)
await q('2 group by coach', { measures: ['Bookings.revenue'], dimensions: ['Bookings.coach'], order: { 'Bookings.coach': 'asc' } },
  (d) => d.length === 2 && Number(d.find((r) => r['Bookings.coach'] === 'Remy')?.['Bookings.revenue']) === 1200)
```

The first query has two measures and no dimensions. It must produce one row. The second has one measure and a dimension. Its assertion expects two rows and explicitly checks Remy’s revenue. It does not verify Nok’s amount or the row order. The supplementary contract suite checks both rows and their order.

Source `basin-cube/workers/app/test/checks.ts:47`

```ts
await q('3 filter coach = Nok', { measures: ['Bookings.count'], filters: [{ member: 'Bookings.coach', operator: 'equals', values: ['Nok'] }] },
  (d) => Number(d[0]?.['Bookings.count']) === 2)
await q('4 time dimension by week', { measures: ['Bookings.count'], timeDimensions: [{ dimension: 'Bookings.bookedAt', granularity: 'week' }] },
  (d) => d.length === 2 && d.reduce((s, r) => s + Number(r['Bookings.count']), 0) === 4)
await q('5 time dimension with date range', { measures: ['Bookings.count'], timeDimensions: [{ dimension: 'Bookings.bookedAt', dateRange: ['2026-10-01', '2026-10-05'] }] },
  (d) => Number(d[0]?.['Bookings.count']) === 3)
```

The third query tests equality on the coach member. The number two is a row count. The two equal amounts must remain independent observations.

The fourth query groups by week. Its assertion checks the number of buckets and the sum of their counts. It does not assert the timestamp labels. A shifted label can pass if the number of groups stays the same. A product that shows weekly cohorts should add an assertion on the actual start of each week.

The fifth query asks for 1 through 5 October 2026. Three seeded rows lie inside the range. The final org-a row is later. There is no booking exactly at the end boundary. This fixture cannot establish whether an end instant is inclusive. Test that distinction separately before using an adjacent date range for a financial statement.

Source `basin-cube/workers/app/test/checks.ts:54`

```ts
const meta = await request('/cubejs-api/v1/meta')
console.log(`${meta.status === 200 ? 'PASS' : 'FAIL'}  6 meta endpoint [HTTP ${meta.status}]`); meta.status === 200 ? pass++ : fail++

const mcp = await request('/mcp', { method: 'POST', headers: { 'content-type': 'application/json', accept: 'application/json, text/event-stream' },
  body: JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'tools/list', params: {} }) })
const mcpText = await mcp.text()
const mcpOk = mcp.status === 200 && mcpText.includes('discover') && mcpText.includes('load')
```

The sixth check reads metadata and verifies the response status. A healthy response that lacks a required measure can still pass. Add a comparison of member names, declared types and visibility for each role.

The seventh uses the Model Context Protocol. A client requests a list of tools and accepts either structured data or a stream. The test searches the response text for two terms. It does not execute a protected query, check tool argument types or verify row ownership. A complete tool acceptance test should load the same controlled totals with two authorized sessions and one denied session.

Source `basin-cube/workers/app/test/checks.ts:63`

```ts
console.log(`\nRESULT: ${pass} passed, ${fail} failed`)
await mf?.dispose()
process.exit(fail ? 1 : 0)
```

The final count determines the process status. A rejected promise before this point can also terminate the process. Check whether a result summary exists before treating an early exit as a failed numeric comparison.

## Locate failures by layer

| Symptom | First comparison | Next action |
|---|---|---|
| Local migration fails | Working directory and statement boundaries | Run the fixture against an empty test database |
| Local totals pass, deployed totals differ | Deployment and database binding | Confirm the tested data revision |
| Metadata passes and load fails | Requested names against returned metadata | Compare dialect and generated statement |
| Tool discovery succeeds and execution fails | Session, permissions and tool arguments | Compare the same authorized web query |
| Week buckets look wrong | Stored integer and chosen time zone | Inspect the boundary instants |
| A second workspace shows prior rows | Cache identity and provider replacement | Repeat the same query in reverse order |

**Key insight.** A test of one visible organization establishes a positive result for that organization. To check isolation, use a different visible value in each tenant. Also test a caller who lacks membership. The demo intentionally accepts arbitrary organization headers. Do not apply a production denial expectation to this demo without replacing its extractor.

## Reproduce the observations

From src.CubeBasin run `node verify.mjs` to check the migration and pure helpers. Use `node contracts.mjs` for the application constructors. The second command installs dependencies temporarily. The SQLite adapter implements only the statement methods needed by these tests. Neither command starts a real Cloudflare Worker. The upstream test separately exercises the runtime and network path when started in its intended environment.

## Continue

[Deployment and proof limits](05-deployment.md) · [Request path](03-request.md) · [Product release checks](../../markdown/10-verification.md)
