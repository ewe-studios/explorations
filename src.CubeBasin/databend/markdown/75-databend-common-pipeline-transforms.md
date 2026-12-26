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
