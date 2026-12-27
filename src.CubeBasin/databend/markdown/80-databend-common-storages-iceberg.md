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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-pipeline-transforms](75-databend-common-pipeline-transforms.md) · `dependencies` · `src/query/pipeline/transforms`
- [databend / databend-common-pipeline](59-databend-common-pipeline.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-statistics](26-databend-common-statistics.md) · `dependencies` · `src/common/statistics`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-storages-orc](82-databend-common-storages-orc.md) · `dependencies` · `src/query/storages/orc`
- [databend / databend-common-storages-parquet](84-databend-common-storages-parquet.md) · `dependencies` · `src/query/storages/parquet`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/query/users`
- [databend / databend-storages-common-cache](89-databend-storages-common-cache.md) · `dependencies` · `src/query/storages/common/cache`
- [databend / databend-storages-common-stage](94-databend-storages-common-stage.md) · `dependencies` · `src/query/storages/common/stage`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/storages/common/table_meta`

### Manifests that reference this package

- [databend / databend-common-storages-factory](78-databend-common-storages-factory.md) · `dependencies` · `src/query/storages/iceberg`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/storages/iceberg`

## Source coverage

This directory contains 14 tracked paths outside nested package directories. The index found declarations in 13. The following files have the most matches. Counts include fields and test helpers.

- `src/query/storages/iceberg/src/catalog.rs` · 78 matches
- `src/query/storages/iceberg/src/table.rs` · 42 matches
- `src/query/storages/iceberg/src/storage_policy.rs` · 41 matches
- `src/query/storages/iceberg/src/append.rs` · 39 matches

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
