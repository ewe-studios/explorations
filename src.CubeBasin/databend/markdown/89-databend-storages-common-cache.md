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
