# 5. Put the numbers inside your product

Build a screen for someone who has a decision to make. The operations lead wants to know whether to add coaching capacity. The product lead wants to know where checkout fails. Putting every available number on one screen makes it difficult to answer either question.

## Design the first screen

Use the examples from earlier lessons as separate test fixtures. They do not represent a joined dataset. This proposed screen brings multiple services into the same interface while keeping the meaning of each card visible.

| Card | Definition | Interaction | What a click should reveal |
|---|---|---|---|
| Booked value | Sum of booking amounts for the chosen period and currency | Choose a coach | Matching booking IDs and dates when permitted |
| Demand | Count of bookings by week | Choose a week | Daily breakdown with the same filters |
| Checkout | Eligible attempts that completed within one hour | Choose a product | Eligible, converted and pending counts |
| Help after checkout | Next recorded action after checkout start | Choose a path | A bounded breakdown by device or platform |
| Return visits | Classic day-one retention for mature cohorts | Choose a cohort | The entry and activity rules |
| Data status | Latest verified historical coverage | Open details | Source, observation cutoff and last successful refresh |

For a single total use a number with its unit. To compare coaches use bars with a common baseline. For a trend use a time series with consistently spaced buckets. Distinguish a known zero from a day with missing events. A funnel needs counts at each step, a retention grid needs cohort sizes, and a path diagram needs an explicit start event. Each visualization should have a table equivalent for inspection and accessibility.

## Wire two services into one product API

Give the browser a small product-facing contract. The following URL and response are a proposed design. The sample Workers do not implement this route. A server validates a report name and parameters, resolves permissions, builds the corresponding fixed query, and adds freshness information that the presentation layer needs.

```http
GET /reports/booked-value?from=2026-10-01&until=2026-10-11&group=coach
```

```json
{
  "report": "booked-value",
  "version": 1,
  "source": "bookings",
  "period": {"from":"2026-10-01","untilExclusive":"2026-10-11","zone":"UTC"},
  "unit": "demo amount",
  "rows": [{"coach":"Nok","amount":600},{"coach":"Remy","amount":1200}],
  "coverageThrough": null
}
```

Here `untilExclusive` means October 11 starts the next interval. Translate that contract deliberately into the underlying database’s time predicates. Test exactly midnight and the last supported instant before midnight. A null coverage value means unknown. Never substitute the time the browser received the response.

```mermaid
flowchart TD
 A[Signed in browser] --> B[Report API]
 B --> C[Resolve tenant and report permissions]
 C --> D[Booking request]
 C --> E[Historical request]
 D --> F[Rows plus source information]
 E --> G[Rows plus coverage information]
 F --> H[Render independent cards]
 G --> H
```

Request the two cards independently. If historical reads fail, show the live card with a separate failure message for history. On a filter change cancel obsolete requests or discard responses for the previous selection. Clear visible results immediately when a user switches organizations or signs out. Include the current filter state in the accessible chart description so that a screenshot can be interpreted later.

## Choose an integration surface

| Interface | Good use | Check first |
|---|---|---|
| React analysis builder | Let an analyst explore available measures | Which members should be exposed, and how much can a query cost? |
| REST metadata and load | Embed a stable card, build a mobile client or generate a report | Which response shape, units and filters are guaranteed? |
| Dashboard routes | Store reusable layouts | Who owns the layout and who can edit or reset it? |
| MCP | Let a tool discover available questions and execute bounded queries | Which credentials and tenant scope travel with each call? |
| SQL and table inspection | Investigate a discrepancy as an authorized operator | Is direct access isolated from customers and audited? |
| Scheduled refresh job | Prepare expensive summaries or send a digest | Can the same job run twice safely and detect partial failure? |

MCP is a protocol for tools to advertise operations to a client. To inspect the sample, send the following body to `POST /mcp` with JSON content type and an `Accept` header of `application/json, text/event-stream`. Supply the service’s required credentials. The local contract checks discovery and load names in the tool list on both hosts. Listing a tool alone cannot prove that executing it is authorized or correct.

```json
{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}
```

The historical service registers the selected cubes and explicitly enables the tool application. Its security context is empty. This is a critical difference from the booking demo’s organization predicate. A shared query token can limit entry to a service while giving everyone who has it the same view of the rows.

Source `icelight/workers/query-api/src/query/handler.ts:358`

```ts
  for (const cube of cubes) {
    semanticLayer.registerCube(cube);
  }

  const cubeApp = createCubeApp({
    semanticLayer,
    extractSecurityContext: async () => ({}),
    // MCP server at /mcp, plus the interactive MCP app
    mcp: { enabled: true, app: true },
  });

  // Forward request to cube app
  return cubeApp.fetch(withoutAnonymousCacheBypass(c.req.raw, c.env), c.env, c.executionCtx);
```

The booking UI disables its AI feature. A tool endpoint and a conversational product experience require different integration work. For an assistant, show the chosen measure, filters, time period and source beside its answer. Give it a read-only allowlist. Reject requests for hidden identity fields even if phrased as a request to summarize them.

Source `basin-cube/workers/app/ui/src/App.tsx:6`

```tsx
const ORGS = ['remy', 'org-a', 'org-b']
// enableAI needs /api/ai routes this Worker doesn't serve.
const features = { useAnalysisBuilder: true, enableAI: false }

export function App() {
  const [org, setOrg] = useState(ORGS[0])
```

## Save a dashboard safely

Icelight stores dashboard definitions in D1. The historical data stays in the analytical table. A missing dashboard database binding can break saved layouts while event queries still work.

Source `icelight/workers/query-api/src/dashboards/routes.ts:62`

```ts
  // Middleware to check D1 binding
  app.use('*', async (c, next) => {
    if (!c.env.DB) {
      return c.json({ success: false, error: 'Dashboard storage not configured (D1 binding missing)' }, 500);
    }
    await next();
  });

  // GET /api/dashboards - List all active dashboards
```

On an isolated development instance, start with `GET /api/dashboards`. Then send this minimal JSON to `POST /api/dashboards`. It creates an empty layout for learning the storage contract. Use a real diagram or table definition from the application before expecting data to appear.

```json
{"name":"Coaching operations","config":{"portlets":[]}}
```

Source `icelight/workers/query-api/src/dashboards/routes.ts:194`

```ts
    if (!body.name || typeof body.name !== 'string') {
      return c.json({ success: false, error: 'Name is required' } satisfies DashboardResponse, 400);
    }

    if (!body.config || !body.config.portlets) {
      return c.json({ success: false, error: 'Config with portlets is required' } satisfies DashboardResponse, 400);
    }

    const db = createDb(c.env.DB!);
    const id = generateId();
    const timestamp = now();
```

Record the returned ID. Fetch it at `GET /api/dashboards/{id}`. Change the title with `PUT` and a body containing the new `name`. Reload and inspect the stored value. Promoting a dashboard through `POST /api/dashboards/{id}/set-default` changes shared state. Reserve that operation for a separate sandbox. Inspect the scheduled demo reset before storing work you want to keep.

```mermaid
flowchart LR
 A[Save layout] --> B[Store configuration in D1]
 B --> C[Load configuration]
 C --> D[Authorize current viewer]
 D --> E[Execute each allowed query]
 E --> F[Render current results]
```

The authorization step in that lifecycle is a production requirement. Apply it to the dashboard, its queries, drill-downs and exports on every read. A saved layout must never grant its creator’s privileges to a later viewer. If a measure disappears, show which card needs migration and preserve the rest of the layout.

## Apply the same design to an API product

Imagine your product sells document conversions. A customer sends one conversion request. A timeout prompts the client to retry twice. The server completes the original job and the payment system records one billable unit. Operations wants to see three HTTP requests. The customer wants to see one completed conversion. Finance wants to see one verified charge. All three answers can be correct.

| Record | One row means | Keep these keys | Suggested report |
|---|---|---|---|
| Request | One HTTP attempt | Request ID, job ID, tenant, route template | Traffic, errors and latency |
| Job | One accepted conversion | Job ID, tenant, status, completion time | Completed work and time to completion |
| Usage change | One signed adjustment | Tenant, ledger position, job ID, unit | Invoiced usage and credits |

Use a route template such as `/jobs/{id}` for grouping. A raw path can carry a private identifier and create one group per job. Store durations with an explicit unit. For an error rate, divide failed requests by eligible requests over the same interval. For a completion rate, start with accepted jobs and define how long a job can remain pending. A failed retry does not make a completed job fail. For latency, describe the percentile and population. A p95 of two seconds means roughly 95 percent of the measured calls finished within two seconds. Combining daily p95 values by averaging them does not recover the weekly p95.

A direct join from the one charge to the three request rows repeats the charge three times. Aggregate requests by tenant and job first, then compare to usage at a compatible grain. If credits are possible, sum signed changes before joining. Preserve jobs without charges for investigation. The [multi-fact planner walkthrough](../drizzle-cube/markdown/11-plan.md) explains which model shapes the local library recognizes.

For a daily digest, persist the report version, tenant, reporting interval and recipient scope with the scheduled job. Use those fields to identify retries. Resolve access again before sending, record the generation used and suppress duplicate sends. If coverage is incomplete, label the digest provisional or postpone it. A scheduled job should never turn a missing day into a reported zero.

## Make the access boundary testable

Create two test accounts with different data. Request the same report as A, B, A. Then change the organization header while signed in as A. A real product should reject the mismatch or ignore it and derive A from verified membership. The demo will let the caller choose. Do not expose it as a customer service unchanged.

Source `icelight/workers/query-api/src/query/protection.ts:24`

```ts
 * Require `Authorization: Bearer <API_TOKEN>` when API_TOKEN is set
 */
export function apiAuth(): MiddlewareHandler<{ Bindings: ProtectionEnv }> {
  return async (c, next) => {
    if (c.env.API_TOKEN) {
      return bearerAuth({ token: c.env.API_TOKEN })(c, next);
    }
    await next();
  };
}
```

For the historical service, add tenant identity at ingestion, preserve it through transformation and require it when reading. Where no trustworthy tenant column exists, isolate the underlying stores or restrict the service to its intended single customer. Adding a UI filter cannot repair missing ownership. Restrict raw queries separately because a direct SQL call can bypass cube logic.

**Exercise.** Revoke access while an old dashboard tab remains open. Revisit the card, use a saved link, request a CSV through your proposed export path and repeat the question through tool access. All paths must deny new reads. Check that the app clears stale values and cannot retrieve a previous customer’s result from a shared cache.

[Dashboard lifecycle and scheduled reset](../icelight/markdown/10-state.md) · [Add a plugin cube](11-contributions.md) · [Authorization review](06-api.md)

[Previous lesson](17-journeys.md) · [Course map](README.md) · [Next lesson](19-operate.md)
