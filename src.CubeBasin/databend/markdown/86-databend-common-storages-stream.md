# databend-common-storages-stream

Implements the stream storage module. Check the selected table engine before using this path to explain a query.

Source `databend/src/query/storages/stream/Cargo.toml:1`. This page covers `src/query/storages/stream` at `7b08e8480d1c`.

## Where the code lives

`src/query/storages/stream/src/lib.rs`, `src/query/storages/stream/src/stream_table.rs`, `src/query/storages/stream/src/stream_status_table_func.rs`, `src/query/storages/stream/src/stream_backlog_table_func.rs`.

Selected declarations and module names in source order include `stream_backlog_table_func`, `stream_status_table_func`, `stream_table`, `StreamTable`, `StreamStatus`, `StreamStatusTable`, `StreamBacklogTable`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/storages/stream"] --> N2["Cargo.toml"] --> N3["databend-common-storages-stream"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-catalog`, `databend-common-exception`, `databend-common-expression`, `databend-common-license`, `databend-common-meta-app`, `databend-common-pipeline`, `databend-common-sql`, `databend-common-storage`, `databend-common-storages-fuse`, `databend-storages-common-table-meta`.

Other manifests here that declare this name include `databend-enterprise-query`, `databend-query`, `databend-common-storages-factory`, `databend-common-storages-system`.

Declared dependencies include `async-backtrace`, `async-trait`, `databend-common-base`, `databend-common-catalog`, `databend-common-exception`, `databend-common-expression`, `databend-common-license`, `databend-common-meta-app`, `databend-common-pipeline`, `databend-common-sql`, `databend-common-storage`, `databend-common-storages-fuse`, `databend-storages-common-table-meta`, `fastrace`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-enterprise-query"] --> N1["databend-common-storages-stream"] --> N2["async-backtrace"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-license](24-databend-common-license.md) · `dependencies` · `src/common/license`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-pipeline](59-databend-common-pipeline.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/sql`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/query/storages/fuse`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/storages/common/table_meta`

### Manifests that reference this package

- [databend / databend-common-storages-factory](78-databend-common-storages-factory.md) · `dependencies` · `src/query/storages/stream`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/query/storages/stream`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/query/storages/stream`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/storages/stream`

## Source coverage

This directory contains 5 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `src/query/storages/stream/src/stream_table.rs` · 48 matches
- `src/query/storages/stream/src/stream_status_table_func.rs` · 22 matches
- `src/query/storages/stream/src/stream_backlog_table_func.rs` · 22 matches
- `src/query/storages/stream/src/lib.rs` · 3 matches

## Read the implementation

Source `databend/src/query/storages/stream/src/lib.rs:15`

```rs
pub mod stream_backlog_table_func;
pub mod stream_status_table_func;
pub mod stream_table;
```

Source `databend/src/query/storages/stream/src/stream_table.rs:15`

```rs
use std::any::Any;
use std::sync::Arc;

use databend_common_catalog::cache_policy::CachePolicy;
```

Source `databend/src/query/storages/stream/src/stream_table.rs:19`

```rs
use databend_common_catalog::catalog::Catalog;
use databend_common_catalog::catalog::StorageDescription;
use databend_common_catalog::plan::DataSourcePlan;
use databend_common_catalog::plan::PartStatistics;
```

## Verification

**Change impact.** Check the contract in `databend-enterprise-query` when changing `databend-common-storages-stream`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](87-databend-common-storages-system.md)
