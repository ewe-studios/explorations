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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-config](51-databend-common-config.md) · `dependencies` · `src/query/config`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-storages-basic](77-databend-common-storages-basic.md) · `dependencies` · `src/query/storages/basic`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/query/storages/fuse`
- [databend / databend-common-storages-iceberg](80-databend-common-storages-iceberg.md) · `dependencies` · `src/query/storages/iceberg`
- [databend / databend-common-storages-paimon](83-databend-common-storages-paimon.md) · `dependencies` · `src/query/storages/paimon`
- [databend / databend-common-storages-stream](86-databend-common-storages-stream.md) · `dependencies` · `src/query/storages/stream`
- [databend / databend-storages-common-index](90-databend-storages-common-index.md) · `dependencies` · `src/query/storages/common/index`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/storages/common/table_meta`

### Manifests that reference this package

- [databend / databend-query-task-support](66-databend-query-task-support.md) · `dependencies` · `src/query/storages/factory`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/storages/factory`

## Source coverage

This directory contains 3 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `src/query/storages/factory/src/storage_factory.rs` · 23 matches
- `src/query/storages/factory/src/lib.rs` · 1 matches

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
