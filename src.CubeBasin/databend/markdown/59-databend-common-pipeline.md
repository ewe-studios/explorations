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
