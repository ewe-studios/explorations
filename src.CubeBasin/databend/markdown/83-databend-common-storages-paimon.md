# databend-common-storages-paimon

Implements the paimon storage module. Check the selected table engine before using this path to explain a query.

Source `databend/src/query/storages/paimon/Cargo.toml:1`. This page covers `src/query/storages/paimon` at `7b08e8480d1c`.

## Where the code lives

`src/query/storages/paimon/src/lib.rs`, `src/query/storages/paimon/src/error.rs`, `src/query/storages/paimon/src/table.rs`, `src/query/storages/paimon/src/source.rs`, `src/query/storages/paimon/src/catalog.rs`, `src/query/storages/paimon/src/database.rs`.

Selected declarations and module names in source order include `catalog`, `partition`, `predicate`, `source`, `system`, `table`, `write`, `PaimonTableDescriptor`, `PaimonTable`, `table_load_count_for_test`, `reset_table_load_count_for_test`, `PaimonTableSource`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/storages/paimon"] --> N2["Cargo.toml"] --> N3["databend-common-storages-paimon"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-base`, `databend-common-catalog`, `databend-common-exception`, `databend-common-expression`, `databend-common-meta-app`, `databend-common-pipeline`, `databend-common-pipeline-transforms`, `databend-common-storage`, `databend-common-users`, `databend-storages-common-table-meta`.

Other manifests here that declare this name include `databend-query`, `databend-common-storages-factory`.

Declared dependencies include `arrow-array`, `arrow-cast`, `arrow-schema`, `async-backtrace`, `async-trait`, `chrono`, `databend-common-ast`, `databend-common-base`, `databend-common-catalog`, `databend-common-exception`, `databend-common-expression`, `databend-common-meta-app`, `databend-common-pipeline`, `databend-common-pipeline-transforms`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-query"] --> N1["databend-common-storages-paimon"] --> N2["arrow-array"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-pipeline-transforms](75-databend-common-pipeline-transforms.md) · `dependencies` · `src/query/pipeline/transforms`
- [databend / databend-common-pipeline](59-databend-common-pipeline.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/query/users`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/storages/common/table_meta`

### Manifests that reference this package

- [databend / databend-common-storages-factory](78-databend-common-storages-factory.md) · `dependencies` · `src/query/storages/paimon`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/storages/paimon`

## Source coverage

This directory contains 40 tracked paths outside nested package directories. The index found declarations in 39. The following files have the most matches. Counts include fields and test helpers.

- `src/query/storages/paimon/src/catalog.rs` · 66 matches
- `src/query/storages/paimon/src/system/mod.rs` · 49 matches
- `src/query/storages/paimon/src/table.rs` · 44 matches
- `src/query/storages/paimon/src/system/table.rs` · 32 matches

## Read the implementation

Source `databend/src/query/storages/paimon/src/lib.rs:15`

```rs
mod catalog;
mod database;
mod error;
mod partition;
```

Source `databend/src/query/storages/paimon/src/error.rs:15`

```rs
use databend_common_exception::ErrorCode;
use databend_common_exception::Result;

pub(crate) fn read_only(operation: &str) -> ErrorCode {
```

Source `databend/src/query/storages/paimon/src/table.rs:15`

```rs
use std::any::Any;
use std::collections::BTreeMap;
use std::collections::HashMap;
use std::fmt;
```

## Verification

Start with `src/query/storages/paimon/tests/catalog.rs`, `src/query/storages/paimon/tests/common/mod.rs`, `src/query/storages/paimon/tests/connection_options.rs`, `src/query/storages/paimon/tests/partition.rs`.

**Change impact.** Check the contract in `databend-query` when changing `databend-common-storages-paimon`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](84-databend-common-storages-parquet.md)
