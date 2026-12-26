# databend-common-storages-factory

Implements the factory storage module. Check the selected table engine before using this path to explain a query.

Source `databend/src/query/storages/factory/Cargo.toml:1`. This page covers `src/query/storages/factory` at `7b08e8480d1c`.

## Where the code lives

`src/query/storages/factory/src/lib.rs`, `src/query/storages/factory/src/storage_factory.rs`.

Selected declarations and module names in source order include `databend_common_storages_fuse`, `databend_storages_common_index`, `databend_common_catalog`, `storage_factory`, `StorageCreator`, `FuseTableCreator`, `StorageDescriptor`, `Storage`, `StorageFactory`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/storages/factory"] --> N2["Cargo.toml"] --> N3["databend-common-storages-factory"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-catalog`, `databend-common-config`, `databend-common-exception`, `databend-common-meta-app`, `databend-common-storages-basic`, `databend-common-storages-fuse`, `databend-common-storages-iceberg`, `databend-common-storages-paimon`, `databend-common-storages-stream`, `databend-storages-common-index`, `databend-storages-common-table-meta`.

Other manifests here that declare this name include `databend-query`, `databend-query-task-support`.

Declared dependencies include `databend-common-catalog`, `databend-common-config`, `databend-common-exception`, `databend-common-meta-app`, `databend-common-storages-basic`, `databend-common-storages-fuse`, `databend-common-storages-iceberg`, `databend-common-storages-paimon`, `databend-common-storages-stream`, `databend-storages-common-index`, `databend-storages-common-table-meta`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-query"] --> N1["databend-common-storages-factory"] --> N2["databend-common-catalog"]
```

## Read the implementation

Source `databend/src/query/storages/factory/src/lib.rs:17`

```rs
pub use databend_common_storages_fuse as fuse;
pub use databend_storages_common_index as index;
mod storage_factory;
```

Source `databend/src/query/storages/factory/src/storage_factory.rs:15`

```rs
use std::collections::HashMap;
use std::sync::Arc;

pub use databend_common_catalog::catalog::StorageDescription;
```

Source `databend/src/query/storages/factory/src/lib.rs:21`

```rs
pub use databend_common_catalog::table::NavigationPoint;
pub use databend_common_catalog::table::Table;
pub use databend_common_catalog::table::TableStatistics;
pub use storage_factory::StorageCreator;
```

## Verification

**Change impact.** Check the contract in `databend-query` when changing `databend-common-storages-factory`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](79-databend-common-storages-fuse.md)
