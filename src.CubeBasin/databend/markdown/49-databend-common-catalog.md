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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-component](73-databend-common-component.md) · `dependencies` · `src/query/common/component`
- [databend / databend-common-config](51-databend-common-config.md) · `dependencies` · `src/query/config`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-io](23-databend-common-io.md) · `dependencies` · `src/common/io`
- [databend / databend-common-meta-api](33-databend-common-meta-api.md) · `dependencies` · `src/meta/api`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-meta-store](46-databend-common-meta-store.md) · `dependencies` · `src/meta/store`
- [databend / databend-common-metrics](25-databend-common-metrics.md) · `dependencies` · `src/common/metrics`
- [databend / databend-common-pipeline](59-databend-common-pipeline.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-settings](63-databend-common-settings.md) · `dependencies` · `src/query/settings`
- [databend / databend-common-statistics](26-databend-common-statistics.md) · `dependencies` · `src/common/statistics`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/query/users`
- [databend / databend-storages-common-session](93-databend-storages-common-session.md) · `dependencies` · `src/query/storages/common/session`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/storages/common/table_meta`

### Manifests that reference this package

- [databend / databend-bendsave](06-databend-bendsave.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-pipeline-transforms](75-databend-common-pipeline-transforms.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-sql-test-support](76-databend-common-sql-test-support.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-storages-basic](77-databend-common-storages-basic.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-storages-factory](78-databend-common-storages-factory.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-storages-iceberg](80-databend-common-storages-iceberg.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-storages-information-schema](81-databend-common-storages-information-schema.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-storages-orc](82-databend-common-storages-orc.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-storages-paimon](83-databend-common-storages-paimon.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-storages-parquet](84-databend-common-storages-parquet.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-storages-stage](85-databend-common-storages-stage.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-storages-stream](86-databend-common-storages-stream.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/query/catalog`
- [databend / databend-enterprise-features](54-databend-enterprise-features.md) · `dependencies` · `src/query/catalog`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/query/catalog`
- [databend / databend-query-task-support](66-databend-query-task-support.md) · `dependencies` · `src/query/catalog`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/catalog`
- [databend / databend-storages-common-cache](89-databend-storages-common-cache.md) · `dependencies` · `src/query/catalog`
- [databend / databend-storages-common-io](91-databend-storages-common-io.md) · `dependencies` · `src/query/catalog`
- [databend / databend-storages-common-pruner](92-databend-storages-common-pruner.md) · `dependencies` · `src/query/catalog`
- [databend / databend-storages-common-stage](94-databend-storages-common-stage.md) · `dependencies` · `src/query/catalog`

## Source coverage

This directory contains 58 tracked paths outside nested package directories. The index found declarations in 56. The following files have the most matches. Counts include fields and test helpers.

- `src/query/catalog/src/table.rs` · 137 matches
- `src/query/catalog/src/runtime_filter_info.rs` · 134 matches
- `src/query/catalog/src/plan/partition.rs` · 94 matches
- `src/query/catalog/src/catalog/interface.rs` · 93 matches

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
