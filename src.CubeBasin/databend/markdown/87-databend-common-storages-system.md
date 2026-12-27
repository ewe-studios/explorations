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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-cloud-control](15-databend-common-cloud-control.md) · `dependencies` · `src/common/cloud_control`
- [databend / databend-common-config](51-databend-common-config.md) · `dependencies` · `src/query/config`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/query/functions`
- [databend / databend-common-management](58-databend-common-management.md) · `dependencies` · `src/query/management`
- [databend / databend-common-meta-api](33-databend-common-meta-api.md) · `dependencies` · `src/meta/api`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-pipeline](59-databend-common-pipeline.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/sql`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-storages-basic](77-databend-common-storages-basic.md) · `dependencies` · `src/query/storages/basic`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/query/storages/fuse`
- [databend / databend-common-storages-stream](86-databend-common-storages-stream.md) · `dependencies` · `src/query/storages/stream`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/query/users`
- [databend / databend-storages-common-cache](89-databend-storages-common-cache.md) · `dependencies` · `src/query/storages/common/cache`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/storages/common/table_meta`

### Manifests that reference this package

- [databend / databend-common-storages-information-schema](81-databend-common-storages-information-schema.md) · `dependencies` · `src/query/storages/system`
- [databend / databend-query-task-support](66-databend-query-task-support.md) · `dependencies` · `src/query/storages/system`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/storages/system`

## Source coverage

This directory contains 48 tracked paths outside nested package directories. The index found declarations in 47. The following files have the most matches. Counts include fields and test helpers.

- `src/query/storages/system/src/query_log_table.rs` · 74 matches
- `src/query/storages/system/src/table.rs` · 55 matches
- `src/query/storages/system/src/lib.rs` · 47 matches
- `src/query/storages/system/src/util.rs` · 34 matches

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
