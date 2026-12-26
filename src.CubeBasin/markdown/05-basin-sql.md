# Translate a cube query into Basin SQL

Icelight uses the Drizzle Postgres proxy to reach Basin Structured Query Language (SQL). The compiler emits a familiar dialect. The proxy must translate parameters, pagination and rows.

```mermaid
flowchart TD
    N0["Postgres placeholders"] --> N1["Literal formatting"] --> N2["Pagination rewrite"] --> N3["Web request"]
```


Source `icelight/workers/query-api/src/query/basin-drizzle.ts:17`

```ts
export function formatValue(value: unknown): string {
  if (value === null || value === undefined) {
    return 'NULL';
  }
  if (typeof value === 'number') {
    return Number.isFinite(value) ? String(value) : 'NULL';
  }
```

## Preserve value semantics

The formatter maps absent values and nonfinite numbers to NULL. It emits booleans as constants and dates as timestamp literals. Strings double embedded apostrophes. Arrays become make_array calls. Objects become quoted serialized data. The scanner tracks single and double quotes and consumes all digits of a placeholder. A missing indexed value throws when substitution runs. An empty parameter array returns the original text.

For a filter on O'Neil, the literal becomes `'O''Neil'`. A quoted '$1' remains text. A tenth parameter must remain distinct from the first. This is a limited scanner for compiler output. Keep arbitrary user text away from it.


Source `icelight/workers/query-api/src/query/basin-drizzle.ts:111`

```ts
 * `LIMIT n+m` and the first m rows are dropped after the query returns.
 */
export function rewriteForBasin(query: string): BasinQuery {
  const limitOffset = /\slimit\s+(\d+)\s+offset\s+(\d+)\s*$/i.exec(query);
  if (limitOffset) {
    const limit = parseInt(limitOffset[1], 10);
    const offset = parseInt(limitOffset[2], 10);
```

A trailing LIMIT 10 OFFSET 20 becomes a limit of 30. The proxy discards the first 20 returned rows. A bare offset removes the suffix and discards rows locally. The special case depends on the trailing syntax. A large offset can move many unused records. Require deterministic ordering with a unique tie breaker. Prefer a bounded continuation key for long exports.

## Trace the network call


Source `icelight/workers/query-api/src/query/basin-sql.ts:80`

```ts
  const warehouse = config.warehouseName.includes('_')
    ? config.warehouseName
    : `${config.accountId}_${config.warehouseName}`;
  const url = `https://api.sql.cloudflarestorage.com/api/v1/accounts/${config.accountId}/basin-sql/query/${bucketName}`;
  const start = Date.now();

  try {
```

The client derives a bucket from the warehouse suffix. With account acct and bucket sales it sends warehouse acct_sales and the query string. The bearer credential belongs to the Worker. A failed web response and a successful web response with success false both become failures. The client reads the first service error when available.

The result metadata includes column names, types, row count, elapsed time and available scan metrics. For method all, a row with keys b then a and schema order a then b must become an array in schema order. The proxy uses the first object keys only when schema names are unavailable. Other methods retain objects. Inspect `icelight/workers/query-api/src/query/basin-drizzle.ts:156`.



```mermaid
flowchart TD
    N0["Result schema"] --> N1["Column order"] --> N2["Positional rows"] --> N3["Drizzle"]
```

**Key insight.** Count returned rows and bytes scanned separately. A one-row sum can scan a long history. A dashboard that pages through raw rows can repeat much of that work. Compare a cold query with a warm query and a precomputed daily table.

## Continue

[Product guide](README.md) · [All repositories](../README.md) · [Next chapter](06-api.md)
