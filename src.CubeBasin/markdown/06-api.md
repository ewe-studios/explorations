# Give dashboards and tools one access policy

The application programming interface (API) serves several different callers. An analyst who can read aggregate totals should not automatically receive raw event properties, database metadata or other users' saved filters.

```mermaid
flowchart TD
    N0["Authenticated request"] --> N1["Resolve membership"] --> N2["Allowed cubes"] --> N3["Scoped result"]
```

## Map the surfaces before exposing them

| Surface | Local implementation | Product decision |
|---|---|---|
| GET /api/config | Reports whether a token and public demo are enabled | Return flags only |
| GET /cubejs-api/v1/meta | Describes the registered model | Restrict visible members by role |
| POST /cubejs-api/v1/load | Executes a semantic question | Require scope and a bounded window |
| POST /cubejs-api/v1/batch | Groups questions | Bound count and total work |
| /cubejs-api/v1/sql and /dry-run | Preview routes in the local library | Limit schema disclosure |
| POST /cubejs-api/v1/explain | Local Hono handler | Verify driver support before offering plans |
| /mcp | Model Context Protocol tools | Bind tool identity to membership |
| POST /query | Icelight raw statement | Reserve for isolated administration |
| GET /tables/:namespace and /tables/:namespace/:table | List and describe | Restrict catalog visibility |
| /api/dashboards | D1 layout operations | Enforce owner and tenant on every operation |


Source `drizzle-cube/src/adapters/hono/index.ts:266`

```ts
  app.post(`${basePath}/load`, (c) => httpHandler.handleLoadPost(createHonoPort(c), baseContext(c)))
  app.get(`${basePath}/load`, (c) => httpHandler.handleLoadGet(createHonoPort(c), baseContext(c)))
  app.post(`${basePath}/batch`, (c) => httpHandler.handleBatchPost(createHonoPort(c), baseContext(c)))
  app.get(`${basePath}/meta`, (c) => httpHandler.handleMetaGet(createHonoPort(c), baseContext(c)))
  app.post(`${basePath}/sql`, (c) => httpHandler.handleSqlPost(createHonoPort(c), baseContext(c)))
  app.get(`${basePath}/sql`, (c) => httpHandler.handleSqlGet(createHonoPort(c), baseContext(c)))
  app.post(`${basePath}/dry-run`, (c) => httpHandler.handleDryRunPost(createHonoPort(c), baseContext(c)))
```


Source `icelight/workers/query-api/src/query/handler.ts:208`

```ts
  }

  // Validate SQL for security
  const validation = validateSql(body.sql, {
    selectOnly: true,
    maxQueryLength: 50000,
    requireLimitForNonAggregated: true,
```

The raw endpoint accepts a body such as `{"sql":"SELECT count(*) FROM analytics.events","format":"json"}`. It checks required configuration first. Malformed input and validation errors return 400. Missing configuration returns 500. It formats a result as requested. It also maps a failed execution result to 400, so status alone cannot identify a bad query.

The guard sets a maximum length of 50000 and a maximum limit of 10000. It requires a limit for nonaggregate reads. The code compares JavaScript string length even though the error message says bytes. See `icelight/packages/sql-guard/src/validator.ts:97`. A valid SELECT can still read every tenant. Keep this endpoint separate from customer reporting.


Source `icelight/workers/query-api/src/dashboards/routes.ts:72`

```ts
    const db = createDb(c.env.DB!);

    const rows = await db
      .select()
      .from(dashboards)
      .where(eq(dashboards.isActive, true))
      .orderBy(asc(dashboards.displayOrder), desc(dashboards.createdAt));
```

## Distinguish the two bearer credentials

The setup helper at `icelight/scripts/setup/steps/query-api.ts:177` writes CF_ACCOUNT_ID, CF_API_TOKEN and INGEST_AUTH_TOKEN. It does not set API_TOKEN. The upstream Cloudflare credential gives the Worker access to Basin. It does not authenticate a viewer. Confirm the deployed application requires authentication independently. When API_TOKEN is present, even /health requires it. The configuration route remains public. The [read contract](../icelight/markdown/09-read-contract.md) traces both paths.

## Close the access gaps

Icelight checks a shared bearer credential only when API_TOKEN exists. Its cube context is empty. The Events relation has no tenant predicate. Dashboard listing checks active status. The default dashboard route can create a record on a read. A product must scope list, default selection, reset, lookup, creation, update and deletion. Use tenant-qualified uniqueness for the default. Test two simultaneous first visits.

Use the permission check in [Rocketflare](../rocketflare-plugins/markdown/00-overview.md) as the starting point. Its service limits a batch to 50 and a Postgres statement to 20000 milliseconds. See `rocketflare-plugins/plugins/analytics/src/services/cube-limits.ts:14`. Implement equivalent budgets for the Basin transport independently. A client timeout alone cannot prove the upstream query stopped.



```mermaid
flowchart TD
    N0["Saved chart"] --> N1["Authorize layout"] --> N2["Revalidate members"] --> N3["Load fresh data"]
```

**Key insight.** A tool request and a chart can call the same compiler while using different identity paths. The [agent plugin](../drizzle-cube-plugin/markdown/00-overview.md) can fall back to web routes. Require identical decisions on both. Refuse missing scope before metadata, cache access or execution. Treat hidden dimensions as presentation preferences until access tests prove otherwise.

## Continue

[Product guide](README.md) · [All repositories](../README.md) · [Next chapter](07-metrics.md)
