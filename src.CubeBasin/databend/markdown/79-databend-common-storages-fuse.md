# databend-common-storages-fuse

Implements the fuse storage module. Check the selected table engine before using this path to explain a query.

Source `databend/src/query/storages/fuse/Cargo.toml:1`. This page covers `src/query/storages/fuse` at `7b08e8480d1c`.

## Where the code lives

`src/query/storages/fuse/src/lib.rs`, `src/query/storages/fuse/src/constants.rs`, `src/query/storages/fuse/src/fuse_part.rs`, `src/query/storages/fuse/src/fuse_type.rs`, `src/query/storages/fuse/src/fuse_table.rs`, `src/query/storages/fuse/src/fuse_column.rs`.

Selected declarations and module names in source order include `io`, `operations`, `pruning`, `segment_zone_map`, `statistics`, `table_functions`, `constants`, `databend_common_catalog`, `fuse_column`, `fuse_part`, `fuse_table`, `fuse_type`, `retry`, `databend_storages_common_index`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/storages/fuse"] --> N2["Cargo.toml"] --> N3["databend-common-storages-fuse"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-base`, `databend-common-catalog`, `databend-common-column`, `databend-common-config`, `databend-common-exception`, `databend-common-expression`, `databend-common-functions`, `databend-common-hashtable`, `databend-common-io`, `databend-common-license`, `databend-common-meta-app`, `databend-common-metrics`, `databend-common-pipeline`, `databend-common-pipeline-transforms`, `databend-common-sql`, `databend-common-statistics`, `databend-common-storage`, `databend-common-tracing`, `databend-common-users`, `databend-enterprise-features`, `databend-storages-common-blocks`, `databend-storages-common-cache`, `databend-storages-common-index`, `databend-storages-common-io`, `databend-storages-common-pruner`, `databend-storages-common-session`, `databend-storages-common-table-meta`.

Other manifests here that declare this name include `databend-enterprise-query`, `databend-query`, `databend-common-storages-factory`, `databend-common-storages-stream`, `databend-common-storages-system`.

Declared dependencies include `databend-common-ast`, `databend-common-base`, `databend-common-catalog`, `databend-common-column`, `databend-common-config`, `databend-common-exception`, `databend-common-expression`, `databend-common-functions`, `databend-common-hashtable`, `databend-common-io`, `databend-common-license`, `databend-common-meta-app`, `databend-common-metrics`, `databend-common-pipeline`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-enterprise-query"] --> N1["databend-common-storages-fuse"] --> N2["databend-common-ast"]
```

## Read the implementation

Source `databend/src/query/storages/fuse/src/lib.rs:29`

```rs
mod constants;
mod fuse_column;
mod fuse_part;
mod fuse_table;
```

Source `databend/src/query/storages/fuse/src/lib.rs:33`

```rs
mod fuse_type;
mod retry;

#[cfg(test)]
```

Source `databend/src/query/storages/fuse/src/lib.rs:64`

```rs
pub mod io;
pub mod operations;
pub mod pruning;
mod pruning_pipeline;
```

## Verification

Start with `src/query/storages/fuse/tests/it/main.rs`, `src/query/storages/fuse/tests/it/missing_file.rs`, `src/query/storages/fuse/tests/it/selected_row_offsets.rs`, `src/query/storages/fuse/tests/it/statistics_reducers.rs`.

**Change impact.** Check the contract in `databend-enterprise-query` when changing `databend-common-storages-fuse`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](80-databend-common-storages-iceberg.md)
