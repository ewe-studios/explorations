# databend-common-tracing

Connects engine operations to diagnostic traces.

Source `databend/src/common/tracing/Cargo.toml:1`. This page covers `src/common/tracing` at `7b08e8480d1c`.

## Where the code lives

`src/common/tracing/src/lib.rs`, `src/common/tracing/src/init.rs`, `src/common/tracing/src/config.rs`, `src/common/tracing/src/filter.rs`, `src/common/tracing/src/loggers.rs`, `src/common/tracing/src/structlog.rs`.

Selected declarations and module names in source order include `module_tag`, `crash_hook`, `closure_name`, `GlobalLogger`, `start_trace_for_remote_request`, `inject_span_to_tonic_request`, `init_logging`, `Config`, `FileConfig`, `StderrConfig`, `OTLPConfig`, `QueryLogConfig`, `ProfileLogConfig`, `StructLogConfig`, `TracingConfig`, `LogFormat`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/common/tracing"] --> N2["Cargo.toml"] --> N3["databend-common-tracing"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-exception`, `databend-common-meta-app-storage`.

Other manifests here that declare this name include `databend-binaries`, `databend-meta-binaries`, `databend-meta-cli-config`, `databend-common-meta-control`, `databend-meta-runtime`, `databend-common-meta-store`, `databend-common-config`, `databend-enterprise-query`, `databend-common-pipeline`, `databend-common-pipeline-transforms`, `databend-query`, `databend-common-sql`, `databend-common-storages-fuse`.

Declared dependencies include `anyhow`, `arrow-array`, `arrow-schema`, `async-channel`, `backtrace`, `concurrent-queue`, `databend-common-base`, `databend-common-exception`, `databend-common-meta-app-storage`, `defer`, `fastrace`, `fastrace-opentelemetry`, `inventory`, `itertools`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-binaries"] --> N1["databend-common-tracing"] --> N2["anyhow"]
```

## Read the implementation

Source `databend/src/common/tracing/src/lib.rs:18`

```rs
mod config;
mod crash_hook;
mod filter;
mod init;
```

Source `databend/src/common/tracing/src/lib.rs:22`

```rs
mod loggers;
pub mod module_tag;
mod panic_hook;
mod remote_log;
```

Source `databend/src/common/tracing/src/lib.rs:26`

```rs
mod structlog;

mod predefined_tables;
mod query_log_collector;
```

## Verification

Start with `src/common/tracing/tests/it/logger.rs`, `src/common/tracing/tests/it/main.rs`, `src/common/tracing/tests/it/remote_log.rs`.

**Change impact.** Check the contract in `databend-binaries` when changing `databend-common-tracing`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](30-databend-common-vector.md)
