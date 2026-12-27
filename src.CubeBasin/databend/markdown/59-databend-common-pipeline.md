# databend-common-pipeline

Connects processors into an execution pipeline inside Databend. Cloudflare Pipelines runs separately.

Source `databend/src/query/pipeline/Cargo.toml:1`. This page covers `src/query/pipeline` at `7b08e8480d1c`.

## Where the code lives

`src/query/pipeline/src/lib.rs`, `src/query/pipeline/src/core/mod.rs`, `src/query/pipeline/src/basic/mod.rs`, `src/query/pipeline/src/core/pipe.rs`, `src/query/pipeline/src/core/port.rs`, `src/query/pipeline/src/sinks/mod.rs`.

Selected declarations and module names in source order include `basic`, `core`, `sinks`, `sources`, `port`, `port_trigger`, `processor`, `profile`, `finished_chain`, `input_error`, `lock_guard`, `petgraph`, `pipe`, `pipeline`, `sync_task`, `waker`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/pipeline"] --> N2["Cargo.toml"] --> N3["databend-common-pipeline"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-exception`, `databend-common-expression`, `databend-common-tracing`.

Other manifests here that declare this name include `databend-common-catalog`, `databend-common-component`, `databend-common-pipeline-transforms`, `databend-query`, `databend-common-sql`, `databend-common-sql-test-support`, `databend-common-storages-basic`, `databend-common-storages-fuse`, `databend-common-storages-iceberg`, `databend-common-storages-orc`, `databend-common-storages-paimon`, `databend-common-storages-parquet`, `databend-common-storages-stage`, `databend-common-storages-stream`, `databend-common-storages-system`, `databend-query-task-support`.

Declared dependencies include `async-backtrace`, `async-trait`, `databend-common-base`, `databend-common-exception`, `databend-common-expression`, `databend-common-tracing`, `fastrace`, `futures`, `log`, `parking_lot`, `petgraph`, `serde`, `tokio`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-catalog"] --> N1["databend-common-pipeline"] --> N2["async-backtrace"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-tracing](29-databend-common-tracing.md) · `dependencies` · `src/common/tracing`

### Manifests that reference this package

- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-component](73-databend-common-component.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-pipeline-transforms](75-databend-common-pipeline-transforms.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-sql-test-support](76-databend-common-sql-test-support.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-storages-basic](77-databend-common-storages-basic.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-storages-iceberg](80-databend-common-storages-iceberg.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-storages-orc](82-databend-common-storages-orc.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-storages-paimon](83-databend-common-storages-paimon.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-storages-parquet](84-databend-common-storages-parquet.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-storages-stage](85-databend-common-storages-stage.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-storages-stream](86-databend-common-storages-stream.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-query-task-support](66-databend-query-task-support.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/pipeline`

## Source coverage

This directory contains 36 tracked paths outside nested package directories. The index found declarations in 35. The following files have the most matches. Counts include fields and test helpers.

- `src/query/pipeline/src/core/pipeline.rs` · 58 matches
- `src/query/pipeline/src/core/profile.rs` · 44 matches
- `src/query/pipeline/src/core/port.rs` · 43 matches
- `src/query/pipeline/src/core/finished_chain.rs` · 39 matches

## Read the implementation

Source `databend/src/query/pipeline/src/lib.rs:19`

```rs
pub mod basic;
pub mod core;
pub mod sinks;
pub mod sources;
```

Source `databend/src/query/pipeline/src/core/mod.rs:15`

```rs
mod finished_chain;
mod input_error;
mod lock_guard;
mod pipe;
```

Source `databend/src/query/pipeline/src/core/mod.rs:19`

```rs
mod pipeline;
mod pipeline_display;
pub mod port;
pub mod port_trigger;
```

## Verification

**Change impact.** Check the contract in `databend-common-catalog` when changing `databend-common-pipeline`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](60-databend-common-script.md)
