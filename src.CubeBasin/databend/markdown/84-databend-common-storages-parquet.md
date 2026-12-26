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
