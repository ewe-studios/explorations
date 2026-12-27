# databend-common-storages-parquet

Implements the parquet storage module. Check the selected table engine before using this path to explain a query.

Source `databend/src/query/storages/parquet/Cargo.toml:1`. This page covers `src/query/storages/parquet` at `7b08e8480d1c`.

## Where the code lives

`src/query/storages/parquet/src/lib.rs`, `src/query/storages/parquet/src/meta.rs`, `src/query/storages/parquet/src/utils.rs`, `src/query/storages/parquet/src/schema.rs`, `src/query/storages/parquet/src/source.rs`, `src/query/storages/parquet/src/pruning.rs`.

Selected declarations and module names in source order include `parquet_reader`, `copy_into_table`, `meta`, `parquet_part`, `parquet_table`, `parquet_variant_table`, `pruning`, `read_schema`, `read_settings`, `row_group_serde`, `source`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/storages/parquet"] --> N2["Cargo.toml"] --> N3["databend-common-storages-parquet"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-base`, `databend-common-catalog`, `databend-common-exception`, `databend-common-expression`, `databend-common-functions`, `databend-common-meta-app`, `databend-common-metrics`, `databend-common-pipeline`, `databend-common-settings`, `databend-common-statistics`, `databend-common-storage`, `databend-storages-common-cache`, `databend-storages-common-io`, `databend-storages-common-pruner`, `databend-storages-common-stage`, `databend-storages-common-table-meta`.

Other manifests here that declare this name include `databend-query`, `databend-common-storages-basic`, `databend-common-storages-iceberg`, `databend-common-storages-stage`.

Declared dependencies include `arrow-array`, `arrow-buffer`, `arrow-cast`, `arrow-schema`, `async-backtrace`, `async-trait`, `bytes`, `chrono`, `chrono-tz`, `databend-common-ast`, `databend-common-base`, `databend-common-catalog`, `databend-common-exception`, `databend-common-expression`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-query"] --> N1["databend-common-storages-parquet"] --> N2["arrow-array"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/query/functions`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-metrics](25-databend-common-metrics.md) · `dependencies` · `src/common/metrics`
- [databend / databend-common-pipeline](59-databend-common-pipeline.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-settings](63-databend-common-settings.md) · `dependencies` · `src/query/settings`
- [databend / databend-common-statistics](26-databend-common-statistics.md) · `dependencies` · `src/common/statistics`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/storage`
- [databend / databend-storages-common-cache](89-databend-storages-common-cache.md) · `dependencies` · `src/query/storages/common/cache`
- [databend / databend-storages-common-io](91-databend-storages-common-io.md) · `dependencies` · `src/query/storages/common/io`
- [databend / databend-storages-common-pruner](92-databend-storages-common-pruner.md) · `dependencies` · `src/query/storages/common/pruner`
- [databend / databend-storages-common-stage](94-databend-storages-common-stage.md) · `dependencies` · `src/query/storages/common/stage`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/storages/common/table_meta`

### Manifests that reference this package

- [databend / databend-common-storages-basic](77-databend-common-storages-basic.md) · `dependencies` · `src/query/storages/parquet`
- [databend / databend-common-storages-iceberg](80-databend-common-storages-iceberg.md) · `dependencies` · `src/query/storages/parquet`
- [databend / databend-common-storages-stage](85-databend-common-storages-stage.md) · `dependencies` · `src/query/storages/parquet`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/storages/parquet`

## Source coverage

This directory contains 48 tracked paths outside nested package directories. The index found declarations in 47. The following files have the most matches. Counts include fields and test helpers.

- `src/query/storages/parquet/src/parquet_reader/row_group.rs` · 50 matches
- `src/query/storages/parquet/src/source.rs` · 44 matches
- `src/query/storages/parquet/src/parquet_reader/reader/row_group_reader.rs` · 39 matches
- `src/query/storages/parquet/src/parquet_reader/reader/builder.rs` · 36 matches

## Read the implementation

Source `databend/src/query/storages/parquet/src/lib.rs:31`

```rs
mod parquet_part;
mod read_schema;
mod read_settings;
mod utils;
```

Source `databend/src/query/storages/parquet/src/lib.rs:36`

```rs
mod copy_into_table;
mod file_order;
pub mod parquet_reader;
mod parquet_table;
```

Source `databend/src/query/storages/parquet/src/lib.rs:40`

```rs
mod partition;
mod pruning;
mod row_group_serde;
mod source;
```

## Verification

**Change impact.** Check the contract in `databend-query` when changing `databend-common-storages-parquet`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](85-databend-common-storages-stage.md)
