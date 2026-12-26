---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-snowflake
repository: git@github.com:cliftonc/drizzle-snowflake.git
explored_at: 2026-12-26T16:02:59+00:00
language: TypeScript
---
# drizzle-snowflake — Map Snowflake results

This driver adapts the Snowflake client to Drizzle. Use it to compare warehouse execution contracts.

[All repositories](../README.md) · [drizzle-databend](../drizzle-databend/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The connection helper wraps callbacks in promises. A separate execution wrapper requests array mode. The client distinguishes a pool from a single connection. The array path returns column names with rows so the caller can preserve projection order.

```mermaid
flowchart TD
    N0["Drizzle session"] --> N1["Snowflake client"] --> N2["Statement"]
```

## What to check in a product

**Key insight.** Project two joined identifiers and one nullable amount. Check alias case, null handling and numeric precision. Repeat through a pool after a rejected statement. A connection that stays leased after failure can starve unrelated charts.

```mermaid
flowchart TD
    N0["Array mode"] --> N1["Column metadata"] --> N2["Row mapping"]
```

## Source evidence

Source `drizzle-snowflake/src/client.ts:22`

```ts
export function promisifyConnect(
  connection: SnowflakeConnection
): Promise<SnowflakeConnection> {
  return new Promise((resolve, reject) => {
    connection.connect((err, conn) => {
      if (err) {
```

Source `drizzle-snowflake/src/client.ts:59`

```ts
export function promisifyExecuteArrayMode(
  connection: SnowflakeConnection,
  sqlText: string,
  binds: unknown[]
): Promise<{ statement: snowflake.RowStatement; rows: unknown[][] }> {
  return new Promise((resolve, reject) => {
```

Source `drizzle-snowflake/src/client.ts:141`

```ts
export async function executeArraysOnClient(
  client: SnowflakeClientLike,
  query: string,
  params: unknown[]
): Promise<ExecuteArraysResult> {
  if (isPool(client)) {
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-snowflake`

Remote `git@github.com:cliftonc/drizzle-snowflake.git`

Revision `eefc610021b2dbaf9ab0a97d77c17f4d70f1d1b2` · 0.1.13 · TypeScript

Repository owner `cliftonc` · License record `No top-level license located`
