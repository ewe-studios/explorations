# databend-common-storages-system

Implements the system storage module. Check the selected table engine before using this path to explain a query.

Source `databend/src/query/storages/system/Cargo.toml:1`. This page covers `src/query/storages/system` at `7b08e8480d1c`.

## Where the code lives

`src/query/storages/system/src/lib.rs`, `src/query/storages/system/src/util.rs`, `src/query/storages/system/src/table.rs`, `src/query/storages/system/src/log_queue.rs`, `src/query/storages/system/src/one_table.rs`, `src/query/storages/system/src/tags_table.rs`.

Selected declarations and module names in source order include `backtrace_table`, `build_options_table`, `caches_table`, `catalogs_table`, `clustering_history_table`, `clusters_table`, `columns_table`, `configs_table`, `constraints_table`, `contributors_table`, `credits_table`, `databases_table`, `engines_table`, `functions_table`, `history_etl_table`, `indexes_table`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/storages/system"] --> N2["Cargo.toml"] --> N3["databend-common-storages-system"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-base`, `databend-common-catalog`, `databend-common-cloud-control`, `databend-common-config`, `databend-common-exception`, `databend-common-expression`, `databend-common-functions`, `databend-common-management`, `databend-common-meta-api`, `databend-common-meta-app`, `databend-common-pipeline`, `databend-common-sql`, `databend-common-storage`, `databend-common-storages-basic`, `databend-common-storages-fuse`, `databend-common-storages-stream`, `databend-common-users`, `databend-storages-common-cache`, `databend-storages-common-table-meta`.

Other manifests here that declare this name include `databend-query`, `databend-common-storages-information-schema`, `databend-query-task-support`.

Declared dependencies include `async-backtrace`, `async-trait`, `chrono`, `databend-common-ast`, `databend-common-base`, `databend-common-catalog`, `databend-common-cloud-control`, `databend-common-config`, `databend-common-exception`, `databend-common-expression`, `databend-common-functions`, `databend-common-management`, `databend-common-meta-api`, `databend-common-meta-app`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-query"] --> N1["databend-common-storages-system"] --> N2["async-backtrace"]
```

## Read the implementation

Source `databend/src/query/storages/system/src/lib.rs:22`

```rs
mod backtrace_table;
mod build_options_table;
mod caches_table;
mod catalogs_table;
```

Source `databend/src/query/storages/system/src/lib.rs:26`

```rs
mod clustering_history_table;
mod clusters_table;
mod columns_table;
mod configs_table;
```

Source `databend/src/query/storages/system/src/lib.rs:30`

```rs
mod constraints_table;
mod contributors_table;
mod credits_table;
mod databases_table;
```

## Verification

**Change impact.** Check the contract in `databend-query` when changing `databend-common-storages-system`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](88-databend-storages-common-blocks.md)
