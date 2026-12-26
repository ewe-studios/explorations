# databend-common-catalog

Defines how the query layer resolves databases and tables.

Source `databend/src/query/catalog/Cargo.toml:1`. This page covers `src/query/catalog` at `7b08e8480d1c`.

## Where the code lives

`src/query/catalog/src/lib.rs`, `src/query/catalog/src/lock.rs`, `src/query/catalog/src/sbbf.rs`, `src/query/catalog/src/table.rs`, `src/query/catalog/src/database.rs`, `src/query/catalog/src/query_kind.rs`.

Selected declarations and module names in source order include `cache_policy`, `catalog`, `catalog_kind`, `cluster_info`, `database`, `lock`, `plan`, `query_kind`, `runtime_filter_info`, `sbbf`, `session_access`, `session_type`, `statistics`, `table`, `table_args`, `table_context`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/catalog"] --> N2["Cargo.toml"] --> N3["databend-common-catalog"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-base`, `databend-common-component`, `databend-common-config`, `databend-common-exception`, `databend-common-expression`, `databend-common-io`, `databend-common-meta-api`, `databend-common-meta-app`, `databend-common-meta-store`, `databend-common-metrics`, `databend-common-pipeline`, `databend-common-settings`, `databend-common-statistics`, `databend-common-storage`, `databend-common-users`, `databend-storages-common-session`, `databend-storages-common-table-meta`.

Other manifests here that declare this name include `databend-bendsave`, `databend-enterprise-query`, `databend-enterprise-features`, `databend-common-pipeline-transforms`, `databend-query`, `databend-common-sql`, `databend-common-sql-test-support`, `databend-common-storages-basic`, `databend-storages-common-cache`, `databend-storages-common-io`, `databend-storages-common-pruner`, `databend-storages-common-stage`, `databend-common-storages-factory`, `databend-common-storages-fuse`, `databend-common-storages-iceberg`, `databend-common-storages-information-schema`, `databend-common-storages-orc`, `databend-common-storages-paimon`, `databend-common-storages-parquet`, `databend-common-storages-stage`, `databend-common-storages-stream`, `databend-common-storages-system`, `databend-query-task-support`.

Declared dependencies include `arrow-schema`, `async-backtrace`, `async-trait`, `chrono`, `databend-common-ast`, `databend-common-base`, `databend-common-component`, `databend-common-config`, `databend-common-exception`, `databend-common-expression`, `databend-common-io`, `databend-common-meta-api`, `databend-common-meta-app`, `databend-common-meta-store`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-bendsave"] --> N1["databend-common-catalog"] --> N2["arrow-schema"]
```

## Read the implementation

Source `databend/src/query/catalog/src/lib.rs:23`

```rs
pub mod cache_policy;
pub mod catalog;
pub mod catalog_kind;
pub mod cluster_info;
```

Source `databend/src/query/catalog/src/lock.rs:15`

```rs
use std::sync::Arc;

use databend_common_exception::Result;
use databend_common_meta_app::schema::LockType;
```

Source `databend/src/query/catalog/src/lib.rs:27`

```rs
pub mod database;
pub mod lock;
pub mod plan;
pub mod query_kind;
```

## Verification

Start with `src/query/catalog/tests/it/cache_policy.rs`, `src/query/catalog/tests/it/main.rs`, `src/query/catalog/tests/it/partitions.rs`, `src/query/catalog/tests/it/projection.rs`.

**Change impact.** Check the contract in `databend-bendsave` when changing `databend-common-catalog`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](50-databend-codegen.md)
