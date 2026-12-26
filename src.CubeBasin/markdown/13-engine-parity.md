# Compare the two Basin drivers before reuse

Houston and Icelight both adapt a Postgres-shaped compiler to Basin. The two implementations differ in capability hints, error handling and result transformation.

```mermaid
flowchart TD
    N0["Icelight"] --> N1["Postgres proxy"] --> N2["Execute query"] --> N3["Object or array rows"]
```


Source `houston/worker/lib/cube/app.ts:150`

```ts
export function semanticLayerFor(ns: string, run: BasinRun, cache?: { provider: CacheProvider; ttlMs: number }) {
  const schema = tables(ns)
  const semanticLayer = new SemanticLayerCompiler({
    drizzle: basinDrizzle(run, schema),
    schema,
    // Basin SQL is close enough to the Postgres dialect (DataFusion); basin-drizzle.ts bridges the rest
    engineType: 'postgres',
```

Houston disables lateral joins and lateral subqueries in common table expressions. This lets the planner select a window strategy for flow analysis. Its application passes a run function into the driver. That function can record the cost of actual executions outside cache hits.


Source `houston/worker/lib/cube/basin-drizzle.ts:88`

```ts
/** Basin answers EXPLAIN with one `plan` row; drizzle-cube's Postgres reader wants a `QUERY PLAN` row per line. */
export function explainRows(rows: Record<string, unknown>[]): Record<string, unknown>[] {
  return rows.flatMap((r) => (typeof r.plan === 'string' ? r.plan.split('\n').map((line) => ({ 'QUERY PLAN': line })) : [r]))
}

/** Runs one Basin SQL query (the caller records its cost and maps errors). */
export type BasinRun = (sql: string) => Promise<Pick<BasinResult, 'rows' | 'columns'>>
```

The explain adapter turns a multiline plan string into separate records under the key QUERY PLAN. For a plan with two lines, expect two records. An ordinary load instead slices rows after offset translation. Both paths can convert rows into positional arrays.


Source `icelight/workers/query-api/src/query/basin-drizzle.ts:156`

```ts
      const result = await executeQuery(basinQuery.sql, config);

      if (!result.success) {
        throw new Error(result.error ?? 'Basin SQL query failed');
      }

      const rows = (result.data ?? []).slice(basinQuery.skipRows);
```

Icelight calls executeQuery directly. It throws on an unsuccessful result and slices data before mapping columns. Its handler constructs the compiler with the Postgres engine, schema, proxy and optional cache. The Houston capability overrides do not appear in that constructor. A successful simple group query cannot establish support for a complex funnel.



```mermaid
flowchart TD
    N0["Houston"] --> N1["Capability flags"] --> N2["Bounded query"] --> N3["Plan row conversion"]
```

**Key insight.** Treat a dialect as a set of tested features. A database that understands a grouped sum can still reject the SQL chosen for a sequence query.

## Compatibility matrix for a product

| Case | Fixture | What to compare |
|---|---|---|
| Alias order | Two columns in reverse object order | Projected array positions |
| Missing key | A property absent on the second event | Null handling and denominator |
| Apostrophe | A coach named O'Neil | Exact round trip |
| Clock | One event on either side of midnight | Local and universal bucket choice |
| Page | Ties at the boundary | Stable order and no overlap |
| Flow | A to B to A for one user | Sequence and strategy |
| Explain | Multiline plan | Plan row names and count |
| Retry | Timeout after a successful write | Stable event key and no duplicate fact |

Run these cases on pinned versions. Houston declares ^0.15.5 in `houston/package.json:26`. Drizby declares ^0.15.3 in `drizby/package.json:48`. To evaluate [Databend](../databend/markdown/00-overview.md), first prove it can resolve the chosen catalog and read the same files. To evaluate [Snowflake](../drizzle-snowflake/markdown/00-overview.md), prove equivalent data and semantics independently. A driver package alone does not establish a connection to the Basin account.

## Continue

[Product guide](README.md) · [All repositories](../README.md) · [Next chapter](00-overview.md)
