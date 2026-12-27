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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`

### Manifests that reference this package

- [databend / databend-binaries](07-databend-binaries.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-cloud-control](15-databend-common-cloud-control.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-column](16-databend-common-column.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-component](73-databend-common-component.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-compress](17-databend-common-compress.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-config](51-databend-common-config.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-formats](56-databend-common-formats.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-grpc](20-databend-common-grpc.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-http](22-databend-common-http.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-io](23-databend-common-io.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-license](24-databend-common-license.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-management](58-databend-common-management.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-meta-api](33-databend-common-meta-api.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-meta-app-storage](34-databend-common-meta-app-storage.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-meta-schema-api-test-suite](44-databend-common-meta-schema-api-test-suite.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-pipeline-transforms](75-databend-common-pipeline-transforms.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-pipeline](59-databend-common-pipeline.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-script](60-databend-common-script.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-settings](63-databend-common-settings.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-sql-test-support](76-databend-common-sql-test-support.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-statistics](26-databend-common-statistics.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-storages-basic](77-databend-common-storages-basic.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-storages-factory](78-databend-common-storages-factory.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-storages-iceberg](80-databend-common-storages-iceberg.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-storages-orc](82-databend-common-storages-orc.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-storages-paimon](83-databend-common-storages-paimon.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-storages-parquet](84-databend-common-storages-parquet.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-storages-stage](85-databend-common-storages-stage.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-storages-stream](86-databend-common-storages-stream.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-tracing](29-databend-common-tracing.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-vector](30-databend-common-vector.md) · `dependencies` · `src/common/exception`
- [databend / databend-enterprise-features](54-databend-enterprise-features.md) · `dependencies` · `src/common/exception`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/common/exception`
- [databend / databend-functions-scalar-datetime](102-databend-functions-scalar-datetime.md) · `dependencies` · `src/common/exception`
- [databend / databend-functions-scalar-geo](98-databend-functions-scalar-geo.md) · `dependencies` · `src/common/exception`
- [databend / databend-planner-replay](68-databend-planner-replay.md) · `dependencies` · `src/common/exception`
- [databend / databend-query-script-udf-support](61-databend-query-script-udf-support.md) · `dependencies` · `src/common/exception`
- [databend / databend-query-task-support](66-databend-query-task-support.md) · `dependencies` · `src/common/exception`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/common/exception`
- [databend / databend-sqllogictests](10-databend-sqllogictests.md) · `dependencies` · `src/common/exception`
- [databend / databend-storages-common-blocks](88-databend-storages-common-blocks.md) · `dependencies` · `src/common/exception`
- [databend / databend-storages-common-cache](89-databend-storages-common-cache.md) · `dependencies` · `src/common/exception`
- [databend / databend-storages-common-index](90-databend-storages-common-index.md) · `dependencies` · `src/common/exception`
- [databend / databend-storages-common-io](91-databend-storages-common-io.md) · `dependencies` · `src/common/exception`
- [databend / databend-storages-common-pruner](92-databend-storages-common-pruner.md) · `dependencies` · `src/common/exception`
- [databend / databend-storages-common-session](93-databend-storages-common-session.md) · `dependencies` · `src/common/exception`
- [databend / databend-storages-common-stage](94-databend-storages-common-stage.md) · `dependencies` · `src/common/exception`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/common/exception`

## Source coverage

This directory contains 22 tracked paths outside nested package directories. The index found declarations in 21. The following files have the most matches. Counts include fields and test helpers.

- `src/common/exception/src/exception.rs` · 86 matches
- `src/common/exception/src/exception_into.rs` · 55 matches
- `src/common/exception/src/exception_backtrace.rs` · 41 matches
- `src/common/exception/src/elf/dwarf_unit.rs` · 32 matches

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
