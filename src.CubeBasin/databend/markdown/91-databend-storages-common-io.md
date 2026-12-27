# databend-storages-common-io

Provides shared storage support for io. Compare the importing engines below before attributing that behavior to Iceberg.

Source `databend/src/query/storages/common/io/Cargo.toml:1`. This page covers `src/query/storages/common/io` at `7b08e8480d1c`.

## Where the code lives

`src/query/storages/common/io/src/lib.rs`, `src/query/storages/common/io/src/files.rs`, `src/query/storages/common/io/src/io_plan.rs`, `src/query/storages/common/io/src/buffer_reader.rs`, `src/query/storages/common/io/src/read_settings.rs`, `src/query/storages/common/io/src/blocking_write.rs`.

Selected declarations and module names in source order include `blocking_write`, `buffer_reader`, `files`, `merge_io_reader`, `merge_io_result`, `range_read`, `read_settings`, `dedup_file_locations`, `Files`, `BufferReader`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/storages/common/io"] --> N2["Cargo.toml"] --> N3["databend-storages-common-io"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-catalog`, `databend-common-exception`, `databend-common-expression`, `databend-common-metrics`.

Other manifests here that declare this name include `databend-query`, `databend-storages-common-cache`, `databend-storages-common-index`, `databend-common-storages-fuse`, `databend-common-storages-parquet`.

Declared dependencies include `async-backtrace`, `async-channel`, `bytes`, `databend-common-base`, `databend-common-catalog`, `databend-common-exception`, `databend-common-expression`, `databend-common-metrics`, `fastrace`, `futures`, `log`, `opendal`, `parquet`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-query"] --> N1["databend-storages-common-io"] --> N2["async-backtrace"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-metrics](25-databend-common-metrics.md) · `dependencies` · `src/common/metrics`

### Manifests that reference this package

- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/query/storages/common/io`
- [databend / databend-common-storages-parquet](84-databend-common-storages-parquet.md) · `dependencies` · `src/query/storages/common/io`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dev-dependencies` · `src/query/storages/common/io`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/storages/common/io`
- [databend / databend-storages-common-cache](89-databend-storages-common-cache.md) · `dependencies` · `src/query/storages/common/io`
- [databend / databend-storages-common-index](90-databend-storages-common-index.md) · `dependencies` · `src/query/storages/common/io`

## Source coverage

This directory contains 14 tracked paths outside nested package directories. The index found declarations in 13. The following files have the most matches. Counts include fields and test helpers.

- `src/query/storages/common/io/src/blocking_write.rs` · 42 matches
- `src/query/storages/common/io/src/range_read/operator.rs` · 37 matches
- `src/query/storages/common/io/src/merge_io_reader.rs` · 22 matches
- `src/query/storages/common/io/src/range_read/merge.rs` · 18 matches

## Read the implementation

Source `databend/src/query/storages/common/io/src/lib.rs:15`

```rs
mod blocking_write;
mod buffer_reader;
mod files;
mod io_plan;
```

Source `databend/src/query/storages/common/io/src/files.rs:15`

```rs
use std::sync::Arc;
use std::time::Instant;

use databend_common_base::runtime::execute_futures_in_parallel;
```

Source `databend/src/query/storages/common/io/src/lib.rs:19`

```rs
mod merge_io_reader;
mod merge_io_result;
mod range_read;
mod read_settings;
```

## Verification

**Change impact.** Check the contract in `databend-query` when changing `databend-storages-common-io`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](92-databend-storages-common-pruner.md)
