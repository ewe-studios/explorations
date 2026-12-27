# Follow a query through both read paths

Icelight can accept a named measure or a statement written by an analyst. Both routes can reach the same warehouse. They reach it through different checks and return different envelopes.

## Identify the caller and the route

Source `icelight/workers/query-api/src/index.ts:43`

```ts
const app = new Hono<{ Bindings: QueryEnv }>();

// Public: tells the UI whether it needs to ask for an API token
app.get('/api/config', (c) =>
  c.json({ authRequired: !!c.env.API_TOKEN, publicDemo: c.env.PUBLIC_DEMO === 'true' })
);

// Mount dashboard routes at /api/dashboards, behind the same auth and rate limit as the query API
for (const path of ['/api/dashboards', '/api/dashboards/*']) {
  app.use(path, apiAuth(), rateLimit<QueryEnv>((env) => env.RATE_LIMITER));
}
app.route('/api/dashboards', createDashboardRoutes());

// Mount the query app for all other routes
app.route('/', queryApp);
```

The main application exposes its configuration flags, attaches dashboard middleware and mounts the query application. The configuration route returns whether the browser should ask for a token and whether the demo is public. It does not perform a read against the catalog. A viewer can obtain those flags even when other routes require authentication.

Source `icelight/workers/query-api/src/query/handler.ts:113`

```ts
  // Optional auth middleware - only applies if API_TOKEN is set
  app.use('*', apiAuth());

  // Per-IP rate limits on everything that can reach Basin SQL or the ingest worker
  const limitQueries = rateLimit<QueryEnv>((env) => env.RATE_LIMITER);
  for (const path of ['/query', '/tables/*', '/cubejs-api/*', '/mcp', '/mcp/*']) {
    app.use(path, limitQueries);
  }
  app.use(
    '/v1/*',
    rateLimit<QueryEnv>((env) => (env.PUBLIC_DEMO === 'true' ? env.DEMO_INGEST_RATE_LIMITER : env.RATE_LIMITER))
  );
```

The query application applies optional bearer authentication before its query limiter. The limiter covers raw reads, table discovery, cube requests and tool paths. Versioned ingest requests select a different limiter in public demo mode. The template gives that limiter 20 requests per 60 seconds. The other read limit is 300 per 60 seconds. Limits run only when the relevant bindings exist.

The health route is under authentication. Its success does not verify the upstream account, the warehouse or the dashboard database. A missing viewer token produces a different failure from a missing upstream credential. Reproduce both when testing deployment.

```mermaid
flowchart TD
    X["Authenticated query request"] --> R{"Route"}
    R -->|query| A["Validate one statement"]
    R -->|tables| B["Validate namespace and name"]
    R -->|cube or tools| C["Register Events"]
    C --> D{"Cache hit"}
    D -->|yes| E["Return previous result"]
    D -->|no| F["Compile and translate"]
    F --> G["Send statement to Basin"]
    A --> G
    B --> G
```

## Submit a raw statement

A body for POST /query has a required sql string and an optional format. The client can ask for json or csv. The handler first checks CF_ACCOUNT_ID, CF_API_TOKEN and WAREHOUSE_NAME. Invalid configuration returns 500 before parsing. Invalid serialized input or a missing statement returns 400. The validation result decides whether the upstream call is allowed.

Source `icelight/workers/query-api/src/query/handler.ts:206`

```ts
      400
    );
  }

  // Validate SQL for security
  const validation = validateSql(body.sql, {
    selectOnly: true,
    maxQueryLength: 50000,
    requireLimitForNonAggregated: true,
    maxLimit: 10000,
  });
  if (!validation.valid) {
    return c.json(
      { success: false, error: `SQL validation failed: ${validation.errors.join('; ')}` } satisfies QueryResponse,
      400
    );
  }

  const config = getBasinConfig(c.env);
```

The route supplies a length of 50000, a maximum limit of 10000 and a limit requirement for nonaggregate reads. The shared guard instead defaults to a length of 10000 with no maximum row limit. The route overrides those settings. The string check uses JavaScript length. It does not count encoded network bytes.

Source `icelight/packages/sql-guard/src/validator.ts:72`

```ts
function isAllowedStatementType(type: StatementType): boolean {
  // SELECT is exact match
  if (type === 'SELECT') return true;
  // SHOW_ prefixed statements are informational
  if (type.startsWith('SHOW_')) return true;
  return false;
}
```

The guard uses sql-query-identifier to classify the statement. It accepts SELECT and recognized informational SHOW types under the read policy. It rejects multiple statements and an empty parser result. The execution-type check rejects modifications. The function-name check and aggregate recognition use text patterns. These rules do not parse an authorization policy.

Source `icelight/packages/sql-guard/src/validator.ts:158`

```ts

  if (cfg.requireLimitForNonAggregated || cfg.maxLimit !== undefined) {
    // Extract LIMIT value
    const limitMatch = sql.match(/\bLIMIT\s+(\d+)/i);
    limitValue = limitMatch ? parseInt(limitMatch[1], 10) : undefined;

    // Check for aggregation patterns
    const aggregationPatterns = [
      /\bCOUNT\s*\(/i,
      /\bSUM\s*\(/i,
      /\bAVG\s*\(/i,
      /\bMIN\s*\(/i,
      /\bMAX\s*\(/i,
      /\bARRAY_AGG\s*\(/i,
      /\bSTRING_AGG\s*\(/i,
      /\bGROUP_CONCAT\s*\(/i,
      /\bGROUP\s+BY\b/i,
    ];
    hasAggregation = aggregationPatterns.some((p) => p.test(sql));
```

For a projection over events without a limit, the local route returns 400 without calling Basin. For a count over the same table, it recognizes aggregation and calls the upstream service. Adding LIMIT 10001 exceeds the configured maximum. The number of rows returned by an aggregate gives no upper bound on the amount of source data scanned.

**Key insight.** The guard answers whether a submitted statement fits the application’s query policy. It never resolves which customer owns a row. A public product interface needs an independently scoped data source or a restricted semantic model.

## Discover tables

Source `icelight/packages/sql-guard/src/identifier.ts:21`

```ts
/**
 * Default configuration values
 */
const DEFAULT_IDENTIFIER_CONFIG: Required<IdentifierConfig> = {
  allowedNamespaces: ['analytics'],
  maxLength: 63,
};
```

The table helper rejects an empty name and names longer than the configured maximum. The first character must be a letter or underscore. Later characters can also be digits. Reserved words fail. The namespace helper additionally checks the allowed names without regard to case. The default list contains analytics. A table name is checked independently.

Source `icelight/workers/query-api/src/query/basin-sql.ts:153`

```ts
export async function listTables(
  namespace: string,
  config: BasinSqlConfig
): Promise<BasinSqlResult> {
  const validation = validateNamespace(namespace);
  if (!validation.valid) {
    return { success: false, error: `Invalid namespace: ${validation.error}` };
  }
  const sql = `SHOW TABLES IN ${validation.sanitized}`;
  return executeQuery(sql, config);
}

/**
```

GET /tables/analytics produces SHOW TABLES IN analytics. GET /tables/analytics/events produces DESCRIBE analytics.events. A rejected namespace returns an error result that the route maps to 400. It does not send the statement. Both handlers need valid upstream configuration. Neither operation uses the generic raw statement validator. They construct their own statements after identifier checks.

## Resolve warehouse and measure

Source `icelight/workers/query-api/src/query/basin-sql.ts:76`

```ts
  config: BasinSqlConfig
): Promise<BasinSqlResult> {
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

The caller can pass sales or acct_sales when the account is acct. Both forms lead to the sales bucket and the acct_sales warehouse. The request contains the warehouse and query fields. The service credential goes into the authorization header. A user token serves a different trust boundary. Do not copy either value into a browser report.

The semantic path starts with a database proxy and an Events schema. It uses the Postgres engine setting to build a query. It registers the configured cubes and supplies an empty security context. No predicate in the checked-in Events base relation restricts rows to a tenant.

Source `icelight/workers/query-api/src/query/handler.ts:350`

```ts

  // Basin SQL is close to the Postgres dialect, so use drizzle-cube's postgres adapter
  const semanticLayer = new SemanticLayerCompiler({
    drizzle: db,
    schema,
    engineType: 'postgres',
    cache: cacheConfig,
  });
  for (const cube of cubes) {
    semanticLayer.registerCube(cube);
  }

  const cubeApp = createCubeApp({
    semanticLayer,
    extractSecurityContext: async () => ({}),
    // MCP server at /mcp, plus the interactive MCP app
    mcp: { enabled: true, app: true },
  });
```

Use the request below for the local fixture. An empty security context is appropriate only for the deliberately shared test population.

```json
{"query":{"measures":["Events.count"]}}
```

The pinned compiler produced the following statement in the local contract test.

```sql
select count("analytics"."events"."message_id") as "Events.count" from "analytics"."events"
```

The request body shape differs from POST /query. A chart calling the semantic endpoint expects member names in the data. A raw editor can select arbitrary column aliases. The contract test returns a single artificial value from its simulated transport. It checks column mapping and query generation separately. It cannot establish that the real account accepts every expression.

## Translate and return the result

```mermaid
sequenceDiagram
    participant D as Drizzle
    participant P as Basin proxy
    participant C as Basin client
    participant B as Query service
    D->>P: Statement and positional values
    P->>C: Inlined and rewritten statement
    C->>B: Bucket endpoint and warehouse body
    B-->>C: Status and result envelope
    C-->>P: Rows and schema metadata
    P-->>D: Rows in requested representation
```

Source `icelight/workers/query-api/src/query/basin-drizzle.ts:153`

```ts
  return drizzle(
    async (query, params, method) => {
      const basinQuery = rewriteForBasin(inlineParams(query, params));
      const result = await executeQuery(basinQuery.sql, config);

      if (!result.success) {
        throw new Error(result.error ?? 'Basin SQL query failed');
      }

      const rows = (result.data ?? []).slice(basinQuery.skipRows);
      if (method === 'all') {
        const columns = result.meta?.columns?.map((c) => c.name) ?? Object.keys(rows[0] ?? {});
        return { rows: rowsToArrays(rows, columns) };
      }
      return { rows };
    },
    { schema }
  );
}
```

The proxy replaces positional values before handling the trailing limit and offset. If a query requests ten rows after twenty, the rewritten statement requests thirty. The proxy discards the first twenty. The result order must be stable across requests. An offset with no limit can cause a large transfer. Prefer a continuation key for an export.

For method all, the proxy uses schema names to arrange positional values. If schema information is absent, it uses keys from the first row. Empty data leaves the proxy with no row keys. For other methods it returns object rows. Compare this with the [Houston driver](../../markdown/13-engine-parity.md) before reusing the same code for plan inspection.

Source `icelight/workers/query-api/src/query/basin-sql.ts:114`

```ts
    const result = await response.json() as BasinSqlApiResponse;

    if (!result.success) {
      return {
        success: false,
        error: result.errors?.[0]?.message || 'Unknown error',
      };
    }

    const columns = result.result?.schema?.map(col => ({
      name: col.name,
      type: columnType(col),
    }));
    const rows = result.result?.rows || [];

    return {
      success: true,
      data: rows,
```

The client distinguishes unsuccessful network status from an unsuccessful service envelope. It extracts the first message when present. A thrown transport or decoding error becomes a failed result. A semantic query turns that failure into an exception. The raw endpoint formats the result and chooses status 200 or 400 from its success value. Do not classify every upstream outage as a user syntax problem.

Source `icelight/workers/query-api/src/query/formatter.ts:28`

```ts
function formatCsv(result: BasinSqlResult): FormattedResult {
  if (!result.success || !result.data || result.data.length === 0) {
    return {
      contentType: 'text/csv',
      body: '',
    };
  }

  const rows = result.data as Record<string, unknown>[];
  const columns = result.meta?.columns?.map(c => c.name) || Object.keys(rows[0]);

  // Header row
  const header = columns.map(escapeCsvValue).join(',');

  // Data rows
```

The structured format includes success, data, metadata and error when present. Comma-separated output uses the schema or the first row for column order. Missing values become empty cells. Objects become serialized text. Quotes are doubled inside quoted fields. A failed export and an empty successful export can both have empty bodies. Always examine status and content type.

## Continue

[Saved reports and caching](10-state.md) · [Event delivery](08-delivery.md) · [Read the guard package](04-icelight-sql-guard.md)
