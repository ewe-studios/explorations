# databend-common-storages-basic

Implements the basic storage module. Check the selected table engine before using this path to explain a query.

Source `databend/src/query/storages/basic/Cargo.toml:1`. This page covers `src/query/storages/basic` at `7b08e8480d1c`.

## Where the code lives

`src/query/storages/basic/src/lib.rs`, `src/query/storages/basic/src/memory_part.rs`, `src/query/storages/basic/src/memory_table.rs`, `src/query/storages/basic/src/recursive_cte_memory_table.rs`, `src/query/storages/basic/src/null/mod.rs`, `src/query/storages/basic/src/view/mod.rs`.

Selected declarations and module names in source order include `null`, `random`, `result_cache`, `view`, `memory_table`, `recursive_cte_memory_table`, `MemoryPartInfo`, `MemoryTable`, `RecursiveCteMemoryTable`, `null_table`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/storages/basic"] --> N2["Cargo.toml"] --> N3["databend-common-storages-basic"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-catalog`, `databend-common-exception`, `databend-common-expression`, `databend-common-meta-app`, `databend-common-meta-store`, `databend-common-pipeline`, `databend-common-storage`, `databend-common-storages-parquet`, `databend-storages-common-blocks`, `databend-storages-common-table-meta`.

Other manifests here that declare this name include `databend-query`, `databend-common-sql`, `databend-common-storages-factory`, `databend-common-storages-information-schema`, `databend-common-storages-system`, `databend-query-task-support`.

Declared dependencies include `arrow`, `async-backtrace`, `async-trait`, `databend-common-base`, `databend-common-catalog`, `databend-common-exception`, `databend-common-expression`, `databend-common-meta-app`, `databend-common-meta-store`, `databend-common-pipeline`, `databend-common-storage`, `databend-common-storages-parquet`, `databend-meta-client`, `databend-storages-common-blocks`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-query"] --> N1["databend-common-storages-basic"] --> N2["arrow"]
```

## Read the implementation

Source `databend/src/query/storages/basic/src/lib.rs:18`

```rs
mod memory_part;
mod memory_table;
mod recursive_cte_memory_table;
```

Source `databend/src/query/storages/basic/src/memory_part.rs:15`

```rs
use std::any::Any;
use std::sync::Arc;

use databend_common_catalog::plan::PartInfo;
```

Source `databend/src/query/storages/basic/src/memory_table.rs:15`

```rs
use std::any::Any;
use std::collections::HashSet;
use std::collections::VecDeque;
use std::sync::Arc;
```

## Verification

**Change impact.** Check the contract in `databend-query` when changing `databend-common-storages-basic`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](78-databend-common-storages-factory.md)
