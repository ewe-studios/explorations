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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`

### Manifests that reference this package

- [databend / databend-bendsave](06-databend-bendsave.md) · `dependencies` · `src/common/base`
- [databend / databend-binaries](07-databend-binaries.md) · `dependencies` · `src/common/base`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/common/base`
- [databend / databend-common-cloud-control](15-databend-common-cloud-control.md) · `dependencies` · `src/common/base`
- [databend / databend-common-column](16-databend-common-column.md) · `dependencies` · `src/common/base`
- [databend / databend-common-config](51-databend-common-config.md) · `dependencies` · `src/common/base`
- [databend / databend-common-expression-test-support](74-databend-common-expression-test-support.md) · `dependencies` · `src/common/base`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/common/base`
- [databend / databend-common-formats](56-databend-common-formats.md) · `dependencies` · `src/common/base`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/common/base`
- [databend / databend-common-grpc](20-databend-common-grpc.md) · `dependencies` · `src/common/base`
- [databend / databend-common-hashtable](21-databend-common-hashtable.md) · `dependencies` · `src/common/base`
- [databend / databend-common-http](22-databend-common-http.md) · `dependencies` · `src/common/base`
- [databend / databend-common-io](23-databend-common-io.md) · `dependencies` · `src/common/base`
- [databend / databend-common-license](24-databend-common-license.md) · `dependencies` · `src/common/base`
- [databend / databend-common-management](58-databend-common-management.md) · `dependencies` · `src/common/base`
- [databend / databend-common-meta-api](33-databend-common-meta-api.md) · `dependencies` · `src/common/base`
- [databend / databend-common-meta-schema-api-test-suite](44-databend-common-meta-schema-api-test-suite.md) · `dependencies` · `src/common/base`
- [databend / databend-common-metrics](25-databend-common-metrics.md) · `dependencies` · `src/common/base`
- [databend / databend-common-pipeline-transforms](75-databend-common-pipeline-transforms.md) · `dependencies` · `src/common/base`
- [databend / databend-common-pipeline](59-databend-common-pipeline.md) · `dependencies` · `src/common/base`
- [databend / databend-common-settings](63-databend-common-settings.md) · `dependencies` · `src/common/base`
- [databend / databend-common-sql-test-support](76-databend-common-sql-test-support.md) · `dependencies` · `src/common/base`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/common/base`
- [databend / databend-common-statistics](26-databend-common-statistics.md) · `dependencies` · `src/common/base`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/base`
- [databend / databend-common-storages-basic](77-databend-common-storages-basic.md) · `dependencies` · `src/common/base`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/common/base`
- [databend / databend-common-storages-iceberg](80-databend-common-storages-iceberg.md) · `dependencies` · `src/common/base`
- [databend / databend-common-storages-orc](82-databend-common-storages-orc.md) · `dependencies` · `src/common/base`
- [databend / databend-common-storages-paimon](83-databend-common-storages-paimon.md) · `dependencies` · `src/common/base`
- [databend / databend-common-storages-parquet](84-databend-common-storages-parquet.md) · `dependencies` · `src/common/base`
- [databend / databend-common-storages-stage](85-databend-common-storages-stage.md) · `dependencies` · `src/common/base`
- [databend / databend-common-storages-stream](86-databend-common-storages-stream.md) · `dependencies` · `src/common/base`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/common/base`
- [databend / databend-common-tracing](29-databend-common-tracing.md) · `dependencies` · `src/common/base`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/common/base`
- [databend / databend-common-version](31-databend-common-version.md) · `dependencies` · `src/common/base`
- [databend / databend-enterprise-features](54-databend-enterprise-features.md) · `dependencies` · `src/common/base`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/common/base`
- [databend / databend-functions-scalar-datetime](102-databend-functions-scalar-datetime.md) · `dependencies` · `src/common/base`
- [databend / databend-functions-scalar-decimal](97-databend-functions-scalar-decimal.md) · `dependencies` · `src/common/base`
- [databend / databend-functions-scalar-math](100-databend-functions-scalar-math.md) · `dependencies` · `src/common/base`
- [databend / databend-meta-binaries](36-databend-meta-binaries.md) · `dependencies` · `src/common/base`
- [databend / databend-meta-runtime](43-databend-meta-runtime.md) · `dependencies` · `src/common/base`
- [databend / databend-query-script-udf-support](61-databend-query-script-udf-support.md) · `dependencies` · `src/common/base`
- [databend / databend-query-script-udf-support](61-databend-query-script-udf-support.md) · `dev-dependencies` · `src/common/base`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/common/base`
- [databend / databend-storages-common-cache](89-databend-storages-common-cache.md) · `dependencies` · `src/common/base`
- [databend / databend-storages-common-index](90-databend-storages-common-index.md) · `dependencies` · `src/common/base`
- [databend / databend-storages-common-io](91-databend-storages-common-io.md) · `dependencies` · `src/common/base`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/common/base`

## Source coverage

This directory contains 90 tracked paths outside nested package directories. The index found declarations in 87. The following files have the most matches. Counts include fields and test helpers.

- `src/common/base/src/base/ordered_float.rs` · 178 matches
- `src/common/base/src/runtime/runtime_tracker.rs` · 97 matches
- `src/common/base/src/runtime/memory/stat_buffer_mem_stat.rs` · 74 matches
- `src/common/base/src/runtime/metrics/registry.rs` · 71 matches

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
