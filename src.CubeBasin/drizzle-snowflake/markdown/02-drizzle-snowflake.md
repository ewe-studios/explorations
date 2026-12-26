# drizzle-snowflake

A drizzle ORM driver for use with Snowflake.

Source `drizzle-snowflake/package.json:1`. This page covers `.` at `eefc610021b2`.

## Where the code lives

`src/index.ts`, `src/snowflake-core/index.ts`, `src/snowflake-core/columns/index.ts`, `src/snowflake-core/query-builders/index.ts`, `vitest.config.ts`, `src/pool.ts`.

Selected declarations and module names in source order include `SnowflakePoolConfig`, `SnowflakeConnectionPoolOptions`, `SnowflakeConnectionConfig`, `createSnowflakeConnectionPool`, `SnowflakeConnection`, `SnowflakeConnectionPool`, `SnowflakeClientLike`, `RowData`, `ExecuteArraysResult`, `isPool`, `promisifyConnect`, `promisifyExecute`, `promisifyExecuteArrayMode`, `prepareParams`, `executeOnClient`, `executeArraysOnClient`.


```mermaid
flowchart TD
    N0["drizzle-snowflake source tree"] --> N1["Root"] --> N2["package.json"] --> N3["drizzle-snowflake"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["drizzle-snowflake"] --> N1["Selected code"] --> N2["index.ts"]
```

## Read the implementation

Source `drizzle-snowflake/src/index.ts:1`

```ts
export * from './client.ts';
export * from './columns.ts';
export * from './driver.ts';
export * from './migrator.ts';
```

Source `drizzle-snowflake/src/snowflake-core/index.ts:1`

```ts
export * from './checks.ts';
export * from './columns/all.ts';
export * from './columns/index.ts';
export * from './db.ts';
```

Source `drizzle-snowflake/src/snowflake-core/columns/index.ts:1`

```ts
export * from './bigint.ts';
export * from './boolean.ts';
export * from './common.ts';
export * from './custom.ts';
```

## Verification

Start with `test/aggregates.test.ts`, `test/client.test.ts`, `test/columns.test.ts`, `test/concurrent.test.ts`.

Declared script names include `build`, `build:declarations`, `test`, `typecheck`, `lint`.

**Scope check.** Use `package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[drizzle-snowflake](00-overview.md) · [Local index](README.md) · [Next chapter](01-architecture.md)
