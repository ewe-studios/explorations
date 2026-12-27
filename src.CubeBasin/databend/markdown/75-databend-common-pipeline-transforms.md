# databend-common-pipeline-transforms

Provides pipeline transforms support within Databend. Check the consumers below to identify which services include it.

Source `databend/src/query/pipeline/transforms/Cargo.toml:1`. This page covers `src/query/pipeline/transforms` at `7b08e8480d1c`.

## Where the code lives

`src/query/pipeline/transforms/src/lib.rs`, `src/query/pipeline/transforms/src/processors/mod.rs`, `src/query/pipeline/transforms/src/processors/memory_settings.rs`, `src/query/pipeline/transforms/src/processors/traits/mod.rs`, `src/query/pipeline/transforms/src/processors/traits/spill.rs`, `src/query/pipeline/transforms/src/processors/transforms/mod.rs`.

Selected declarations and module names in source order include `processors`, `traits`, `memory_settings`, `transforms`, `MemorySettings`, `MemorySettingsBuilder`, `spill`, `Location`, `SpillReader`, `SortSpiller`, `DataBlockSpill`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/pipeline/transforms"] --> N2["Cargo.toml"] --> N3["databend-common-pipeline-transforms"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-catalog`, `databend-common-column`, `databend-common-exception`, `databend-common-expression`, `databend-common-functions`, `databend-common-license`, `databend-common-pipeline`, `databend-common-sql`, `databend-common-tracing`, `databend-storages-common-cache`.

Other manifests here that declare this name include `databend-query-script-udf-support`, `databend-query`, `databend-common-storages-fuse`, `databend-common-storages-iceberg`, `databend-common-storages-orc`, `databend-common-storages-paimon`, `databend-common-storages-stage`.

Declared dependencies include `async-backtrace`, `async-channel`, `async-trait`, `bumpalo`, `bytesize`, `databend-common-base`, `databend-common-catalog`, `databend-common-column`, `databend-common-exception`, `databend-common-expression`, `databend-common-functions`, `databend-common-license`, `databend-common-pipeline`, `databend-common-sql`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-query-script-udf-support"] --> N1["databend-common-pipeline-transforms"] --> N2["async-backtrace"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-column](16-databend-common-column.md) · `dependencies` · `src/common/column`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/query/functions`
- [databend / databend-common-license](24-databend-common-license.md) · `dependencies` · `src/common/license`
- [databend / databend-common-pipeline](59-databend-common-pipeline.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/sql`
- [databend / databend-common-tracing](29-databend-common-tracing.md) · `dependencies` · `src/common/tracing`
- [databend / databend-storages-common-cache](89-databend-storages-common-cache.md) · `dependencies` · `src/query/storages/common/cache`

### Manifests that reference this package

- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/query/pipeline/transforms`
- [databend / databend-common-storages-iceberg](80-databend-common-storages-iceberg.md) · `dependencies` · `src/query/pipeline/transforms`
- [databend / databend-common-storages-orc](82-databend-common-storages-orc.md) · `dependencies` · `src/query/pipeline/transforms`
- [databend / databend-common-storages-paimon](83-databend-common-storages-paimon.md) · `dependencies` · `src/query/pipeline/transforms`
- [databend / databend-common-storages-stage](85-databend-common-storages-stage.md) · `dependencies` · `src/query/pipeline/transforms`
- [databend / databend-query-script-udf-support](61-databend-query-script-udf-support.md) · `dependencies` · `src/query/pipeline/transforms`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/pipeline/transforms`

## Source coverage

This directory contains 73 tracked paths outside nested package directories. The index found declarations in 72. The following files have the most matches. Counts include fields and test helpers.

- `src/query/pipeline/transforms/src/processors/transforms/window/transform_window.rs` · 124 matches
- `src/query/pipeline/transforms/src/processors/transforms/sorts/sort_spill.rs` · 111 matches
- `src/query/pipeline/transforms/src/processors/transforms/sorts/sort_k_way_merge.rs` · 83 matches
- `src/query/pipeline/transforms/src/processors/transforms/sorts/core/list_domain.rs` · 60 matches

## Read the implementation

Source `databend/src/query/pipeline/transforms/src/processors/mod.rs:15`

```rs
mod memory_settings;
pub mod traits;
mod transforms;
```

Source `databend/src/query/pipeline/transforms/src/processors/memory_settings.rs:15`

```rs
use std::fmt::Debug;
use std::sync::Arc;
use std::sync::atomic::Ordering;
```

Source `databend/src/query/pipeline/transforms/src/processors/traits/mod.rs:15`

```rs
mod spill;

pub use spill::*;
```

## Verification

Start with `src/query/pipeline/transforms/tests/it/main.rs`, `src/query/pipeline/transforms/tests/it/merger.rs`, `src/query/pipeline/transforms/tests/it/rows.rs`.

**Change impact.** Check the contract in `databend-query-script-udf-support` when changing `databend-common-pipeline-transforms`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](76-databend-common-sql-test-support.md)
