# drizzle-databend

A drizzle ORM driver for use with Databend. Based on drizzle's Postgres driver surface.

Source `drizzle-databend/package.json:1`. This page covers `.` at `73227d94f095`.

## Where the code lives

`src/index.ts`, `src/databend-core/index.ts`, `src/databend-core/columns/index.ts`, `src/databend-core/query-builders/index.ts`, `vitest.config.ts`, `src/pool.ts`.

Selected declarations and module names in source order include `DatabendPoolConfig`, `DatabendConnectionPoolOptions`, `createDatabendConnectionPool`, `DatabendConnectionPool`, `DatabendClientLike`, `RowData`, `ExecuteArraysResult`, `isPool`, `prepareParams`, `executeOnClient`, `executeArraysOnClient`, `execOnClient`, `closeClientConnection`.


```mermaid
flowchart TD
    N0["drizzle-databend source tree"] --> N1["Root"] --> N2["package.json"] --> N3["drizzle-databend"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["drizzle-databend"] --> N1["Selected code"] --> N2["index.ts"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [bendsql / databend-driver](../../bendsql/markdown/10-databend-driver.md) · `devDependencies` · `^0.34.0`
- [bendsql / databend-driver](../../bendsql/markdown/10-databend-driver.md) · `peerDependencies` · `>=0.34.0`

### Manifests that reference this package

- [drizby / drizby](../../drizby/markdown/02-drizby.md) · `dependencies` · `^0.1.14`
- [drizzle-cube / drizzle-cube](../../drizzle-cube/markdown/02-drizzle-cube.md) · `devDependencies` · `^0.1.12`

## Source coverage

This directory contains 79 tracked paths outside nested package directories. The index found declarations in 52. The following files have the most matches. Counts include fields and test helpers.

- `src/databend-core/query-builders/select.ts` · 57 matches
- `src/session.ts` · 35 matches
- `src/databend-core/columns/custom.ts` · 26 matches
- `src/databend-core/columns/common.ts` · 26 matches

## Read the implementation

Source `drizzle-databend/src/index.ts:1`

```ts
export * from './client.ts';
export * from './columns.ts';
export { alias } from './databend-core/alias.ts';
export { DatabendColumn, DatabendColumnBuilder } from './databend-core/columns/common.ts';
```

Source `drizzle-databend/src/databend-core/index.ts:1`

```ts
export * from './alias.ts';
export * from './columns/index.ts';
export * from './db.ts';
export * from './dialect.ts';
```

Source `drizzle-databend/src/databend-core/columns/index.ts:1`

```ts
export * from './all.ts';
export * from './array.ts';
export * from './bigint.ts';
export * from './binary.ts';
```

## Verification

Start with `test/aggregates.test.ts`, `test/concurrent.test.ts`, `test/cte.test.ts`, `test/databend.test.ts`.

Declared script names include `build`, `build:declarations`, `test`, `db:up`, `db:down`, `db:destroy`, `lint`, `typecheck`.

**Scope check.** Use `package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[drizzle-databend](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
