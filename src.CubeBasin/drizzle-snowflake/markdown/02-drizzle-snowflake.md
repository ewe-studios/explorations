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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [drizby / drizby](../../drizby/markdown/02-drizby.md) · `dependencies` · `^0.1.13`
- [drizzle-cube / drizzle-cube](../../drizzle-cube/markdown/02-drizzle-cube.md) · `devDependencies` · `^0.1.13`

## Source coverage

This directory contains 73 tracked paths outside nested package directories. The index found declarations in 47. The following files have the most matches. Counts include fields and test helpers.

- `src/snowflake-core/query-builders/select.ts` · 62 matches
- `src/session.ts` · 41 matches
- `src/snowflake-core/columns/common.ts` · 37 matches
- `src/driver.ts` · 23 matches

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

[drizzle-snowflake](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
