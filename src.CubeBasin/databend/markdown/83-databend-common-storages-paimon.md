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
