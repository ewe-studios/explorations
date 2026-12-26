# databend-common-base

Provides shared runtime building blocks for Databend services.

Source `databend/src/common/base/Cargo.toml:1`. This page covers `src/common/base` at `7b08e8480d1c`.

## Where the code lives

`src/common/base/src/lib.rs`, `src/common/base/src/headers.rs`, `src/common/base/src/vec_ext.rs`, `src/common/base/src/obfuscator.rs`, `src/common/base/src/http_client.rs`, `src/common/base/src/base/dma.rs`.

Selected declarations and module names in source order include `base`, `containers`, `headers`, `hints`, `http_client`, `mem_allocator`, `obfuscator`, `rangemap`, `runtime`, `vec_ext`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/common/base"] --> N2["Cargo.toml"] --> N3["databend-common-base"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-exception`.

Other manifests here that declare this name include `databend-bendsave`, `databend-binaries`, `databend-common-cloud-control`, `databend-common-column`, `databend-common-grpc`, `databend-common-hashtable`, `databend-common-http`, `databend-common-io`, `databend-common-license`, `databend-common-metrics`, `databend-common-statistics`, `databend-common-storage`, `databend-common-tracing`, `databend-common-version`, `databend-common-meta-api`, `databend-meta-binaries`, `databend-meta-runtime`, `databend-common-meta-schema-api-test-suite`, `databend-common-catalog`, `databend-common-config`, `databend-enterprise-query`, `databend-enterprise-features`, `databend-common-expression`, `databend-common-expression-test-support`, `databend-common-formats`, `databend-common-functions`, `databend-functions-scalar-decimal`, `databend-functions-scalar-math`, `databend-functions-scalar-datetime`, `databend-common-management`, `databend-common-pipeline`, `databend-common-pipeline-transforms`, `databend-query-script-udf-support`, `databend-query`, `databend-common-settings`, `databend-common-sql`, `databend-common-sql-test-support`, `databend-common-storages-basic`, `databend-storages-common-cache`, `databend-storages-common-index`, `databend-storages-common-io`, `databend-storages-common-table-meta`, `databend-common-storages-fuse`, `databend-common-storages-iceberg`, `databend-common-storages-orc`, `databend-common-storages-paimon`, `databend-common-storages-parquet`, `databend-common-storages-stage`, `databend-common-storages-stream`, `databend-common-storages-system`, `databend-common-users`.

Declared dependencies include `databend-base`, `databend-common-exception`, `async-backtrace`, `borsh`, `bytemuck`, `bytes`, `bytesize`, `concurrent-queue`, `crc32fast`, `enquote`, `futures`, `hickory-resolver`, `inferno`, `libc`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-bendsave"] --> N1["databend-common-base"] --> N2["databend-base"]
```

## Read the implementation

Source `databend/src/common/base/src/lib.rs:25`

```rs
pub mod base;
pub mod containers;
pub mod headers;
pub mod hints;
```

Source `databend/src/common/base/src/headers.rs:15`

```rs
pub const HEADER_SESSION: &str = "X-DATABEND-SESSION";
pub const HEADER_SESSION_ID: &str = "X-DATABEND-SESSION-ID";
pub const HEADER_TENANT: &str = "X-DATABEND-TENANT";
pub const HEADER_QUERY_ID: &str = "X-DATABEND-QUERY-ID";
```

Source `databend/src/common/base/src/lib.rs:29`

```rs
pub mod http_client;
pub mod mem_allocator;
pub mod obfuscator;
pub mod rangemap;
```

## Verification

Start with `src/common/base/tests/it/executor_stats.rs`, `src/common/base/tests/it/ext.rs`, `src/common/base/tests/it/fixed_heap.rs`, `src/common/base/tests/it/main.rs`.

**Change impact.** Check the contract in `databend-bendsave` when changing `databend-common-base`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](13-databend-common-building.md)
