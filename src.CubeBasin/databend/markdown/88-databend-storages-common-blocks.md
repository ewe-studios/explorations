# databend-storages-common-blocks

Provides shared storage support for blocks. Compare the importing engines below before attributing that behavior to Iceberg.

Source `databend/src/query/storages/common/blocks/Cargo.toml:1`. This page covers `src/query/storages/common/blocks` at `7b08e8480d1c`.

## Where the code lives

`src/query/storages/common/blocks/src/lib.rs`, `src/query/storages/common/blocks/src/memory.rs`, `src/query/storages/common/blocks/src/parquet_rs.rs`, `src/query/storages/common/blocks/src/parquet_page.rs`, `src/query/storages/common/blocks/src/parquet_read.rs`, `src/query/storages/common/blocks/src/parquet_writer.rs`.

Selected declarations and module names in source order include `thrift_compact`, `parquet_page`, `parquet_read`, `parquet_rs`, `parquet_writer`, `memory`, `InMemoryData`, `RecursiveReaderState`, `InMemoryRecursiveState`, `InMemoryRecursiveDataEntry`, `InMemoryDataKey`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/storages/common/blocks"] --> N2["Cargo.toml"] --> N3["databend-storages-common-blocks"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-exception`, `databend-common-expression`, `databend-storages-common-table-meta`.

Other manifests here that declare this name include `databend-query`, `databend-common-storages-basic`, `databend-storages-common-session`, `databend-common-storages-fuse`.

Declared dependencies include `arrow-array`, `arrow-schema`, `bytes`, `databend-common-exception`, `databend-common-expression`, `databend-storages-common-table-meta`, `parking_lot`, `parquet`, `tokio`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-query"] --> N1["databend-storages-common-blocks"] --> N2["arrow-array"]
```

## Read the implementation

Source `databend/src/query/storages/common/blocks/src/lib.rs:17`

```rs
mod parquet_page;
mod parquet_read;
mod parquet_rs;
mod parquet_writer;
```

Source `databend/src/query/storages/common/blocks/src/memory.rs:15`

```rs
use std::collections::BTreeMap;
use std::collections::HashMap;
use std::sync::Arc;
use std::sync::LazyLock;
```

Source `databend/src/query/storages/common/blocks/src/lib.rs:21`

```rs
pub mod thrift_compact;
pub use parquet_page::*;
pub use parquet_read::*;
pub use parquet_rs::*;
```

## Verification

**Change impact.** Check the contract in `databend-query` when changing `databend-storages-common-blocks`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](89-databend-storages-common-cache.md)
