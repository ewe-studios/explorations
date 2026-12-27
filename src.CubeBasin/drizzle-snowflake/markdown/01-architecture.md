# drizzle-snowflake source map

This driver adapts the Snowflake client to Drizzle. Use it to compare warehouse execution contracts.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-snowflake`

Remote `git@github.com:cliftonc/drizzle-snowflake.git`

Revision `eefc610021b2dbaf9ab0a97d77c17f4d70f1d1b2` · 0.1.13 · TypeScript

Repository owner `cliftonc` · License record `No top-level license located`

## Package boundaries

- [drizzle-snowflake](02-drizzle-snowflake.md) — `package.json`

The inventory uses tracked files at the recorded revision. It counts 73 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["drizzle-snowflake"] --> N1["package.json"] --> N2["drizzle-snowflake"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `src/` | 49 |
| `test/` | 13 |
| `.github/` | 2 |

## Verification targets

Test paths include `test/aggregates.test.ts`, `test/client.test.ts`, `test/columns.test.ts`, `test/concurrent.test.ts`, `test/cte.test.ts`, `test/date-functions.test.ts`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["src/client.ts:22"]
    N0 --> N2["src/client.ts:59"]
    N0 --> N3["src/client.ts:141"]
```

## Entry points

Source `drizzle-snowflake/src/client.ts:22`

```ts
export function promisifyConnect(
  connection: SnowflakeConnection
): Promise<SnowflakeConnection> {
```

Source `drizzle-snowflake/src/client.ts:59`

```ts
export function promisifyExecuteArrayMode(
  connection: SnowflakeConnection,
  sqlText: string,
```

Source `drizzle-snowflake/src/client.ts:141`

```ts
export async function executeArraysOnClient(
  client: SnowflakeClientLike,
  query: string,
```

## Continue

[First package](02-drizzle-snowflake.md) · [All repositories](../../README.md) · [drizzle-databend](../../drizzle-databend/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
