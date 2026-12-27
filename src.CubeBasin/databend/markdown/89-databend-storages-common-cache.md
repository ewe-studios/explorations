# databend-storages-common-cache

Provides shared storage support for cache. Compare the importing engines below before attributing that behavior to Iceberg.

Source `databend/src/query/storages/common/cache/Cargo.toml:1`. This page covers `src/query/storages/common/cache` at `7b08e8480d1c`.

## Where the code lives

`src/query/storages/common/cache/src/lib.rs`, `src/query/storages/common/cache/src/size.rs`, `src/query/storages/common/cache/src/local.rs`, `src/query/storages/common/cache/src/manager.rs`, `src/query/storages/common/cache/src/metrics.rs`, `src/query/storages/common/cache/src/accessor.rs`.

Selected declarations and module names in source order include `backend`, `disk`, `kinds`, `legacy`, `shared`, `size`, `accessor`, `databend_common_catalog`, `databend_storages_common_index`, `databend_storages_common_table_meta`, `handle`, `local`, `manager`, `metrics`, `parquet`, `read`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/storages/common/cache"] --> N2["Cargo.toml"] --> N3["databend-storages-common-cache"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-cache`, `databend-common-catalog`, `databend-common-config`, `databend-common-exception`, `databend-common-expression`, `databend-common-metrics`, `databend-storages-common-index`, `databend-storages-common-io`, `databend-storages-common-table-meta`.

Other manifests here that declare this name include `databend-enterprise-query`, `databend-common-pipeline-transforms`, `databend-query`, `databend-common-sql`, `databend-common-storages-fuse`, `databend-common-storages-iceberg`, `databend-common-storages-parquet`, `databend-common-storages-system`.

Declared dependencies include `arrow`, `databend-base`, `databend-common-base`, `databend-common-cache`, `databend-common-catalog`, `databend-common-config`, `databend-common-exception`, `databend-common-expression`, `databend-common-metrics`, `databend-storages-common-index`, `databend-storages-common-io`, `databend-storages-common-table-meta`, `async-backtrace`, `bytes`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-enterprise-query"] --> N1["databend-storages-common-cache"] --> N2["arrow"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-cache](14-databend-common-cache.md) · `dependencies` · `src/common/cache`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-config](51-databend-common-config.md) · `dependencies` · `src/query/config`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dev-dependencies` · `src/meta/app`
- [databend / databend-common-metrics](25-databend-common-metrics.md) · `dependencies` · `src/common/metrics`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dev-dependencies` · `src/common/storage`
- [databend / databend-storages-common-index](90-databend-storages-common-index.md) · `dependencies` · `src/query/storages/common/index`
- [databend / databend-storages-common-io](91-databend-storages-common-io.md) · `dependencies` · `src/query/storages/common/io`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/storages/common/table_meta`

### Manifests that reference this package

- [databend / databend-common-pipeline-transforms](75-databend-common-pipeline-transforms.md) · `dependencies` · `src/query/storages/common/cache`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/storages/common/cache`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/query/storages/common/cache`
- [databend / databend-common-storages-iceberg](80-databend-common-storages-iceberg.md) · `dependencies` · `src/query/storages/common/cache`
- [databend / databend-common-storages-parquet](84-databend-common-storages-parquet.md) · `dependencies` · `src/query/storages/common/cache`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/query/storages/common/cache`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/query/storages/common/cache`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/storages/common/cache`

## Source coverage

This directory contains 97 tracked paths outside nested package directories. The index found declarations in 96. The following files have the most matches. Counts include fields and test helpers.

- `src/query/storages/common/cache/src/disk/disk_pool.rs` · 90 matches
- `src/query/storages/common/cache/src/disk/disk_cache.rs` · 80 matches
- `src/query/storages/common/cache/tests/it/shared/soak_engine.rs` · 64 matches
- `src/query/storages/common/cache/src/backend/kind_store.rs` · 64 matches

## Read the implementation

Source `databend/src/query/storages/common/cache/src/lib.rs:28`

```rs
mod accessor;
pub mod backend;
pub mod disk;
mod handle;
```

Source `databend/src/query/storages/common/cache/src/lib.rs:32`

```rs
pub mod kinds;
pub mod legacy;
mod local;
mod manager;
```

Source `databend/src/query/storages/common/cache/src/lib.rs:36`

```rs
mod metrics;
mod read;
mod registry;
pub mod shared;
```

## Verification

Start with `src/query/storages/common/cache/tests/alloc_failure.rs`, `src/query/storages/common/cache/tests/evict_memory_limit.rs`, `src/query/storages/common/cache/tests/it/disk/disk_cache.rs`, `src/query/storages/common/cache/tests/it/disk/disk_cached_storage.rs`.

**Change impact.** Check the contract in `databend-enterprise-query` when changing `databend-storages-common-cache`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](90-databend-storages-common-index.md)
