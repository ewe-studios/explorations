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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-meta-store](46-databend-common-meta-store.md) · `dependencies` · `src/meta/store`
- [databend / databend-common-pipeline](59-databend-common-pipeline.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-storages-parquet](84-databend-common-storages-parquet.md) · `dependencies` · `src/query/storages/parquet`
- [databend / databend-storages-common-blocks](88-databend-storages-common-blocks.md) · `dependencies` · `src/query/storages/common/blocks`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/storages/common/table_meta`

### Manifests that reference this package

- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/storages/basic`
- [databend / databend-common-storages-factory](78-databend-common-storages-factory.md) · `dependencies` · `src/query/storages/basic`
- [databend / databend-common-storages-information-schema](81-databend-common-storages-information-schema.md) · `dependencies` · `src/query/storages/basic`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/query/storages/basic`
- [databend / databend-query-task-support](66-databend-query-task-support.md) · `dependencies` · `src/query/storages/basic`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/storages/basic`

## Source coverage

This directory contains 22 tracked paths outside nested package directories. The index found declarations in 21. The following files have the most matches. Counts include fields and test helpers.

- `src/query/storages/basic/src/memory_table.rs` · 40 matches
- `src/query/storages/basic/src/recursive_cte_memory_table.rs` · 31 matches
- `src/query/storages/basic/src/result_cache/common.rs` · 21 matches
- `src/query/storages/basic/src/random/random_table.rs` · 18 matches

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
