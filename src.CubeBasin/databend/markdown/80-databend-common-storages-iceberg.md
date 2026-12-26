# databend-common-storages-iceberg

This is the Iceberg catalog support for databend.

Source `databend/src/query/storages/iceberg/Cargo.toml:1`. This page covers `src/query/storages/iceberg` at `7b08e8480d1c`.

## Where the code lives

`src/query/storages/iceberg/src/lib.rs`, `src/query/storages/iceberg/src/cache.rs`, `src/query/storages/iceberg/src/table.rs`, `src/query/storages/iceberg/src/append.rs`, `src/query/storages/iceberg/src/catalog.rs`, `src/query/storages/iceberg/src/database.rs`.

Selected declarations and module names in source order include `table`, `append`, `catalog`, `iceberg_inspect`, `IcebergTableLoader`, `IcebergTableReader`, `iceberg_table_cache_reader`, `IcebergTable`, `IcebergDataFileMeta`, `IcebergDataFileWriter`, `IcebergCommitSink`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/storages/iceberg"] --> N2["Cargo.toml"] --> N3["databend-common-storages-iceberg"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-base`, `databend-common-catalog`, `databend-common-exception`, `databend-common-expression`, `databend-common-meta-app`, `databend-common-pipeline`, `databend-common-pipeline-transforms`, `databend-common-statistics`, `databend-common-storage`, `databend-common-storages-orc`, `databend-common-storages-parquet`, `databend-common-users`, `databend-storages-common-cache`, `databend-storages-common-stage`, `databend-storages-common-table-meta`.

Other manifests here that declare this name include `databend-query`, `databend-common-storages-factory`.

Declared dependencies include `anyhow`, `arrow-array`, `arrow-cast`, `arrow-schema`, `async-backtrace`, `async-trait`, `chrono`, `databend-common-ast`, `databend-common-base`, `databend-common-catalog`, `databend-common-exception`, `databend-common-expression`, `databend-common-meta-app`, `databend-common-pipeline`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-query"] --> N1["databend-common-storages-iceberg"] --> N2["anyhow"]
```

## Read the implementation

Source `databend/src/query/storages/iceberg/src/lib.rs:21`

```rs
mod append;
pub(crate) mod cache;
mod catalog;
mod credential;
```

Source `databend/src/query/storages/iceberg/src/cache.rs:15`

```rs
use std::borrow::Cow;
use std::sync::Arc;
use std::time::Duration;
```

Source `databend/src/query/storages/iceberg/src/lib.rs:25`

```rs
mod database;
mod iceberg_inspect;
mod parquet_schema;
mod partition;
```

## Verification

**Change impact.** Check the contract in `databend-query` when changing `databend-common-storages-iceberg`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](81-databend-common-storages-information-schema.md)
