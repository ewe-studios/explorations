# 2. Ask the real booking API

The first lesson calculated answers in the browser. Now send the same question through the actual booking handler. Start with a test that needs no cloud account. Then choose whether to run the interactive application.

## Run the checks from this library

Use Node.js 26 and npm with trusted copies of the source repositories. Open a terminal at the root of the explorations repository. The variable below points to the directory containing both `basin-cube` and `icelight`. Change only that path if your checkouts live elsewhere.

```sh
cd src.CubeBasin
export BASIN_SRC=/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin
node --version
node verify.mjs "$BASIN_SRC"
node contracts.mjs "$BASIN_SRC"
node reconcile.mjs
```

The first check runs a migration and pure helpers. The second downloads packages into a temporary directory and sends requests directly to Worker handlers. Look for the message that 20 lesson combinations matched. That means the grouped and ungrouped results, each available filter and both measures matched the demonstration for both organizations. SQLite stands in for D1. Historical requests receive a simulated transport response. The last check is a separate experiment with late records. None of these commands starts a server.

If the first command fails with a missing file, check the directory above the two repositories. If npm cannot fetch dependencies, the pencil exercise and the reconciliation script still work. A failure before a handler runs says nothing about your data.

```mermaid
flowchart TD
 A[Choose a question] --> B{Need a running server?}
 B -->|No| C[Run the contract checks]
 B -->|Yes| D[Start local Worker]
 D --> E[Inspect metadata]
 E --> F[Send a load request]
 C --> G[Compare fixture answers]
 F --> G
```

## Optional local server

The following is a source-derived local recipe for the pinned booking checkout. It needs the project’s Aube toolchain, a shell and an unused port. It writes local dependencies, build output and local D1 state. Use a development checkout. Aube is the project’s package manager. Check that `aube --version` works first. If you already use mise to manage project tools, inspect the tools section of `basin-cube/mise.toml` before installing the declared versions. The repository tasks refer to port variables containing `latest` in this revision. The commands spell out port 8787 to avoid that problem. These commands do not deploy the application.

```sh
cd "$BASIN_SRC/basin-cube/workers/app"
aube install
CI=1 aube exec wrangler d1 migrations apply basin-cube --local
aube exec vite build
aube exec wrangler dev --port 8787
```

The install and migration follow the setup task. The local migration creates the table and seeds it. A successful build alone cannot create a database row.

Source `basin-cube/mise-tasks/app/setup:8`

```sh
if [ "${usage_latest:-false}" = "true" ]; then aube update --latest; fi
aube install
# CI=1 only answers wrangler's "continue?" prompt. Don't set it for aube: it turns shared folders off.
CI=1 aube exec wrangler d1 migrations apply "$APP_NAME" --local
```

The Worker serves the built user interface. Open the local URL printed by Wrangler, choose `org-a`, and select the count measure and coach dimension. Keep that terminal running. Stop the server with Control-C when done.

Source `basin-cube/workers/app/wrangler.jsonc:8`

```jsonc
  // The UI, built into ui/dist by `mise run app:build`. API paths always reach the Worker.
  "assets": {
    "directory": "./ui/dist",
    "not_found_handling": "single-page-application",
    "run_worker_first": ["/cubejs-api/*", "/mcp", "/mcp/*"]
  },
```

The React provider receives the API prefix and the organization header. Changing its key creates a new provider instance. That clears client state for this demo. The backend must independently authorize each request in a real service.

Source `basin-cube/workers/app/ui/src/App.tsx:23`

```tsx
      {/* key: a new provider per organisation, so no cached results leak across tenants */}
      <CubeProvider key={org} apiOptions={{ apiUrl: '/cubejs-api/v1', headers: { 'x-organisation-id': org } }} features={features}>
        <main>
          <AnalysisBuilder maxHeight="calc(100vh - 72px)" />
        </main>
      </CubeProvider>
```

## Discover before guessing

Open a second terminal. Set the URL to the local address shown by the server. A GET asks for metadata, the list of available definitions. A POST sends a question. The response body contains the answer. HTTP status tells you whether the request succeeded.

```sh
BASE=http://localhost:8787
curl -i "$BASE/cubejs-api/v1/meta" -H 'x-organisation-id: org-a'
curl -i "$BASE/cubejs-api/v1/load"   -H 'Content-Type: application/json'   -H 'x-organisation-id: org-a'   -d '{"query":{"measures":["Bookings.revenue"],"dimensions":["Bookings.coach"],"order":{"Bookings.coach":"asc"}}}'
```

Read the response as rows. Look under `data` or, for the response shape handled by the test’s fallback, `results[0].data`. Expect Nok with 600 and Remy with 1,200. The dotted names are literal keys. In JavaScript read `row['Bookings.revenue']`. Inspect the returned type before adding two values. Joining numeric strings can turn 600 and 1200 into 6001200.

## Change one part at a time

Replace only the JSON following `-d`. Keep the outer `query` object. The next request counts Nok’s bookings. The values array contains the coach name. The dimension need not appear on screen to restrict the rows.

```json
{"query":{"measures":["Bookings.count"],"filters":[{"member":"Bookings.coach","operator":"equals","values":["Nok"]}]}}
```

Expect 2. Remove the filter and restrict the date instead. Expect 3. The first three dates lie inside the range. The last is October 10. This example alone cannot prove how the engine handles a timestamp exactly at the upper boundary.

```json
{"query":{"measures":["Bookings.count"],"timeDimensions":[{"dimension":"Bookings.bookedAt","dateRange":["2026-10-01","2026-10-05"]}]}}
```

Replace the date range with a week grouping. Expect two rows whose counts sum to four. Grouping changes the shape of the answer. A range changes which rows enter it. They can be used together when you need both.

```json
{"query":{"measures":["Bookings.count"],"timeDimensions":[{"dimension":"Bookings.bookedAt","granularity":"week"}]}}
```

```mermaid
flowchart LR
 A[HTTP query envelope] --> B[Resolve organization]
 B --> C[Read named cube members]
 C --> D[Execute scoped aggregation]
 D --> E[Return rows keyed by member]
```

## Add a measure with a clear contract

Suppose support needs average booking size. Start with the two existing measures in one request. Divide booked value by count for each returned group. Display an empty state when count is zero. For the overall average, divide the overall sum by the overall count. Averaging group averages fails when group sizes differ. Three bookings averaging 100 and one averaging 500 give 200 overall, even though the unweighted mean of the two averages is 300.

When several clients need that calculation, define it once in the semantic model or a shared report service. Specify the denominator, rounding, currency, null behavior and access scope. Test an empty group, uneven group sizes and a second tenant. Then inspect metadata and compare the UI with an independent calculation. A new measure that requires a new column needs a migration and a matching schema mapping before registration.

Source `basin-cube/workers/app/src/schema.ts:4`

```ts
export const bookings = sqliteTable('bookings', {
  id: integer('id').primaryKey(),
  orgId: text('org_id').notNull(),
  coach: text('coach').notNull(),
  amount: real('amount').notNull(),
  bookedAt: integer('booked_at', { mode: 'timestamp' }).notNull(),
})
```

**Debug in order.** Connection refused means check the running process and port. HTML where you expected JSON means check the API prefix. Unknown members mean inspect metadata on that exact host. A valid response showing 400 bookings suggests the default `remy` sample. Check the organization header. A correct HTTP result with a wrong chart points toward client grouping, formatting or cached state.

[Trace the request in code](../basin-cube/markdown/03-request.md) · [Compare deployments](../basin-cube/markdown/05-deployment.md)

[Previous lesson](14-start.md) · [Course map](README.md) · [Next lesson](16-collect.md)
