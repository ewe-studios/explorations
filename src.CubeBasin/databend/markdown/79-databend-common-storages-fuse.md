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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-column](16-databend-common-column.md) · `dependencies` · `src/common/column`
- [databend / databend-common-config](51-databend-common-config.md) · `dependencies` · `src/query/config`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/query/functions`
- [databend / databend-common-hashtable](21-databend-common-hashtable.md) · `dependencies` · `src/common/hashtable`
- [databend / databend-common-io](23-databend-common-io.md) · `dependencies` · `src/common/io`
- [databend / databend-common-license](24-databend-common-license.md) · `dependencies` · `src/common/license`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-metrics](25-databend-common-metrics.md) · `dependencies` · `src/common/metrics`
- [databend / databend-common-pipeline-transforms](75-databend-common-pipeline-transforms.md) · `dependencies` · `src/query/pipeline/transforms`
- [databend / databend-common-pipeline](59-databend-common-pipeline.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/sql`
- [databend / databend-common-statistics](26-databend-common-statistics.md) · `dependencies` · `src/common/statistics`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-tracing](29-databend-common-tracing.md) · `dependencies` · `src/common/tracing`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/query/users`
- [databend / databend-enterprise-features](54-databend-enterprise-features.md) · `dependencies` · `src/query/ee_features`
- [databend / databend-storages-common-blocks](88-databend-storages-common-blocks.md) · `dependencies` · `src/query/storages/common/blocks`
- [databend / databend-storages-common-cache](89-databend-storages-common-cache.md) · `dependencies` · `src/query/storages/common/cache`
- [databend / databend-storages-common-index](90-databend-storages-common-index.md) · `dependencies` · `src/query/storages/common/index`
- [databend / databend-storages-common-io](91-databend-storages-common-io.md) · `dependencies` · `src/query/storages/common/io`
- [databend / databend-storages-common-pruner](92-databend-storages-common-pruner.md) · `dependencies` · `src/query/storages/common/pruner`
- [databend / databend-storages-common-session](93-databend-storages-common-session.md) · `dependencies` · `src/query/storages/common/session`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/storages/common/table_meta`

### Manifests that reference this package

- [databend / databend-common-storages-factory](78-databend-common-storages-factory.md) · `dependencies` · `src/query/storages/fuse`
- [databend / databend-common-storages-stream](86-databend-common-storages-stream.md) · `dependencies` · `src/query/storages/fuse`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/query/storages/fuse`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/query/storages/fuse`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/storages/fuse`

## Source coverage

This directory contains 326 tracked paths outside nested package directories. The index found declarations in 325. The following files have the most matches. Counts include fields and test helpers.

- `src/query/storages/fuse/src/operations/read/read_state.rs` · 192 matches
- `src/query/storages/fuse/src/io/read/block/low_level_block_reader.rs` · 154 matches
- `src/query/storages/fuse/src/fuse_table.rs` · 142 matches
- `src/query/storages/fuse/src/pruning/pruning_statistics.rs` · 124 matches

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
