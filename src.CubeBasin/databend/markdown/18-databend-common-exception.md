# databend-common-exception

Mask credential query parameters in URLs quoted by error messages.

Source `databend/src/common/exception/Cargo.toml:1`. This page covers `src/common/exception` at `7b08e8480d1c`.

## Where the code lives

`src/common/exception/src/lib.rs`, `src/common/exception/src/redact.rs`, `src/common/exception/src/context.rs`, `src/common/exception/src/exception.rs`, `src/common/exception/src/exception_code.rs`, `src/common/exception/src/exception_into.rs`.

Selected declarations and module names in source order include `exception`, `context`, `databend_common_ast`, `exception_backtrace`, `exception_into`, `redact`, `span`, `redact_url_secrets`, `ErrorFrame`, `ResultExt`, `display_error_stack`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/common/exception"] --> N2["Cargo.toml"] --> N3["databend-common-exception"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`.

Other manifests here that declare this name include `databend-binaries`, `databend-common-base`, `databend-common-cloud-control`, `databend-common-column`, `databend-common-compress`, `databend-common-grpc`, `databend-common-http`, `databend-common-io`, `databend-common-license`, `databend-common-statistics`, `databend-common-storage`, `databend-common-tracing`, `databend-common-vector`, `databend-common-meta-api`, `databend-common-meta-app-storage`, `databend-common-meta-app`, `databend-common-meta-schema-api-test-suite`, `databend-common-catalog`, `databend-common-component`, `databend-common-config`, `databend-enterprise-query`, `databend-enterprise-features`, `databend-common-expression`, `databend-common-formats`, `databend-common-functions`, `databend-functions-scalar-geo`, `databend-functions-scalar-datetime`, `databend-common-management`, `databend-common-pipeline`, `databend-common-pipeline-transforms`, `databend-common-script`, `databend-query-script-udf-support`, `databend-query`, `databend-common-settings`, `databend-common-sql`, `databend-common-sql-test-support`, `databend-common-storages-basic`, `databend-storages-common-blocks`, `databend-storages-common-cache`, `databend-storages-common-index`, `databend-storages-common-io`, `databend-storages-common-pruner`, `databend-storages-common-session`, `databend-storages-common-stage`, `databend-storages-common-table-meta`, `databend-common-storages-factory`, `databend-common-storages-fuse`, `databend-common-storages-iceberg`, `databend-common-storages-orc`, `databend-common-storages-paimon`, `databend-common-storages-parquet`, `databend-common-storages-stage`, `databend-common-storages-stream`, `databend-common-storages-system`, `databend-query-task-support`, `databend-common-users`, `databend-planner-replay`, `databend-sqllogictests`.

Declared dependencies include `databend-common-ast`, `anyhow`, `arrow-flight`, `arrow-schema`, `backtrace`, `bincode`, `cidr`, `geozero`, `http`, `hyper`, `jiff`, `opendal`, `parquet`, `paste`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-binaries"] --> N1["databend-common-exception"] --> N2["databend-common-ast"]
```

## Read the implementation

Source `databend/src/common/exception/src/lib.rs:20`

```rs
mod context;
#[cfg(target_os = "linux")]
mod elf;
pub mod exception;
```

Source `databend/src/common/exception/src/redact.rs:17`

```rs
use std::borrow::Cow;

/// Case-insensitive names of query parameters that carry credentials.
const SENSITIVE_QUERY_PARAMS: &[&str] = &[
```

Source `databend/src/common/exception/src/context.rs:15`

```rs
use std::fmt::Write;

use crate::ErrorCode;
```

## Verification

Start with `src/common/exception/tests/it/error_code_result_ext.rs`, `src/common/exception/tests/it/exception.rs`, `src/common/exception/tests/it/exception_flight.rs`, `src/common/exception/tests/it/main.rs`.

**Change impact.** Check the contract in `databend-binaries` when changing `databend-common-exception`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](19-databend-common-frozen-api.md)
