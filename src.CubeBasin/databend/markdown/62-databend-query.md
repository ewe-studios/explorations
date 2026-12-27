# databend-query

A real-time Cloud Distributed Query Engine

Source `databend/src/query/service/Cargo.toml:1`. This page covers `src/query/service` at `7b08e8480d1c`.

## Where the code lives

`src/query/service/src/lib.rs`, `src/query/service/src/servers/server.rs`, `src/query/service/src/interpreters/common/worker.rs`, `src/query/service/build.rs`, `src/query/service/src/auth.rs`, `src/query/service/src/global_services.rs`.

Selected declarations and module names in source order include `auth`, `builtin`, `catalogs`, `clusters`, `databases`, `ee_features`, `history_tables`, `interpreters`, `locks`, `pipelines`, `schedulers`, `servers`, `sessions`, `share`, `spillers`, `stream`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/service"] --> N2["Cargo.toml"] --> N3["databend-query"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-base`, `databend-common-cache`, `databend-common-catalog`, `databend-common-cloud-control`, `databend-common-column`, `databend-common-component`, `databend-common-compress`, `databend-common-config`, `databend-common-exception`, `databend-common-expression`, `databend-common-formats`, `databend-common-functions`, `databend-common-grpc`, `databend-common-hashtable`, `databend-common-http`, `databend-common-io`, `databend-common-license`, `databend-common-management`, `databend-common-meta-api`, `databend-common-meta-app`, `databend-common-meta-store`, `databend-common-metrics`, `databend-common-pipeline`, `databend-common-pipeline-transforms`, `databend-common-script`, `databend-common-settings`, `databend-common-sql`, `databend-common-statistics`, `databend-common-storage`, `databend-common-storages-basic`, `databend-common-storages-factory`, `databend-common-storages-fuse`, `databend-common-storages-iceberg`, `databend-common-storages-information-schema`, `databend-common-storages-orc`, `databend-common-storages-paimon`, `databend-common-storages-parquet`, `databend-common-storages-stream`, `databend-common-storages-system`, `databend-common-tracing`, `databend-common-users`, `databend-common-version`, `databend-enterprise-features`, `databend-meta-plugin-semaphore`, `databend-meta-runtime`, `databend-query-script-udf-support`, `databend-query-storage-stage-support`, `databend-query-task-support`, `databend-storages-common-blocks`, `databend-storages-common-cache`, `databend-storages-common-index`, `databend-storages-common-io`, `databend-storages-common-session`, `databend-storages-common-stage`, `databend-storages-common-table-meta`.

Other manifests here that declare this name include `databend-bendsave`, `databend-binaries`, `databend-enterprise-query`.

Declared dependencies include `arrow-array`, `arrow-buffer`, `arrow-cast`, `arrow-flight`, `arrow-ipc`, `arrow-json`, `arrow-schema`, `async-backtrace`, `async-channel`, `async-compat`, `async-recursion`, `async-stream`, `async-trait`, `backon`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-bendsave"] --> N1["databend-query"] --> N2["arrow-array"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-cache](14-databend-common-cache.md) · `dependencies` · `src/common/cache`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-cloud-control](15-databend-common-cloud-control.md) · `dependencies` · `src/common/cloud_control`
- [databend / databend-common-column](16-databend-common-column.md) · `dependencies` · `src/common/column`
- [databend / databend-common-component](73-databend-common-component.md) · `dependencies` · `src/query/common/component`
- [databend / databend-common-compress](17-databend-common-compress.md) · `dependencies` · `src/common/compress`
- [databend / databend-common-config](51-databend-common-config.md) · `dependencies` · `src/query/config`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-formats](56-databend-common-formats.md) · `dependencies` · `src/query/formats`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/query/functions`
- [databend / databend-common-grpc](20-databend-common-grpc.md) · `dependencies` · `src/common/grpc`
- [databend / databend-common-hashtable](21-databend-common-hashtable.md) · `dependencies` · `src/common/hashtable`
- [databend / databend-common-http](22-databend-common-http.md) · `dependencies` · `src/common/http`
- [databend / databend-common-io](23-databend-common-io.md) · `dependencies` · `src/common/io`
- [databend / databend-common-license](24-databend-common-license.md) · `dependencies` · `src/common/license`
- [databend / databend-common-management](58-databend-common-management.md) · `dependencies` · `src/query/management`
- [databend / databend-common-meta-api](33-databend-common-meta-api.md) · `dependencies` · `src/meta/api`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-meta-store](46-databend-common-meta-store.md) · `dependencies` · `src/meta/store`
- [databend / databend-common-metrics](25-databend-common-metrics.md) · `dependencies` · `src/common/metrics`
- [databend / databend-common-pipeline-transforms](75-databend-common-pipeline-transforms.md) · `dependencies` · `src/query/pipeline/transforms`
- [databend / databend-common-pipeline](59-databend-common-pipeline.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-script](60-databend-common-script.md) · `dependencies` · `src/query/script`
- [databend / databend-common-settings](63-databend-common-settings.md) · `dependencies` · `src/query/settings`
- [databend / databend-common-sql-test-support](76-databend-common-sql-test-support.md) · `dev-dependencies` · `src/query/sql/test-support`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/sql`
- [databend / databend-common-statistics](26-databend-common-statistics.md) · `dependencies` · `src/common/statistics`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-storages-basic](77-databend-common-storages-basic.md) · `dependencies` · `src/query/storages/basic`
- [databend / databend-common-storages-factory](78-databend-common-storages-factory.md) · `dependencies` · `src/query/storages/factory`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/query/storages/fuse`
- [databend / databend-common-storages-iceberg](80-databend-common-storages-iceberg.md) · `dependencies` · `src/query/storages/iceberg`
- [databend / databend-common-storages-information-schema](81-databend-common-storages-information-schema.md) · `dependencies` · `src/query/storages/information_schema`
- [databend / databend-common-storages-orc](82-databend-common-storages-orc.md) · `dependencies` · `src/query/storages/orc`
- [databend / databend-common-storages-paimon](83-databend-common-storages-paimon.md) · `dependencies` · `src/query/storages/paimon`
- [databend / databend-common-storages-parquet](84-databend-common-storages-parquet.md) · `dependencies` · `src/query/storages/parquet`
- [databend / databend-common-storages-stream](86-databend-common-storages-stream.md) · `dependencies` · `src/query/storages/stream`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/query/storages/system`
- [databend / databend-common-tracing](29-databend-common-tracing.md) · `dependencies` · `src/common/tracing`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/query/users`
- [databend / databend-common-version](31-databend-common-version.md) · `dependencies` · `src/common/version`
- [databend / databend-enterprise-features](54-databend-enterprise-features.md) · `dependencies` · `src/query/ee_features`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dev-dependencies` · `src/query/ee`
- [databend / databend-meta-plugin-semaphore](71-databend-meta-plugin-semaphore.md) · `dependencies` · `src/meta/plugins/semaphore`
- [databend / databend-meta-runtime](43-databend-meta-runtime.md) · `dependencies` · `src/meta/runtime`
- [databend / databend-query-script-udf-support](61-databend-query-script-udf-support.md) · `dependencies` · `src/query/script_udf_support`
- [databend / databend-query-storage-stage-support](65-databend-query-storage-stage-support.md) · `dependencies` · `src/query/storage_stage_support`
- [databend / databend-query-task-support](66-databend-query-task-support.md) · `dependencies` · `src/query/task_support`
- [databend / databend-storages-common-blocks](88-databend-storages-common-blocks.md) · `dependencies` · `src/query/storages/common/blocks`
- [databend / databend-storages-common-cache](89-databend-storages-common-cache.md) · `dependencies` · `src/query/storages/common/cache`
- [databend / databend-storages-common-index](90-databend-storages-common-index.md) · `dependencies` · `src/query/storages/common/index`
- [databend / databend-storages-common-io](91-databend-storages-common-io.md) · `dependencies` · `src/query/storages/common/io`
- [databend / databend-storages-common-pruner](92-databend-storages-common-pruner.md) · `dev-dependencies` · `src/query/storages/common/pruner`
- [databend / databend-storages-common-session](93-databend-storages-common-session.md) · `dependencies` · `src/query/storages/common/session`
- [databend / databend-storages-common-stage](94-databend-storages-common-stage.md) · `dependencies` · `src/query/storages/common/stage`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/storages/common/table_meta`

### Manifests that reference this package

- [databend / databend-bendsave](06-databend-bendsave.md) · `dependencies` · `src/query/service`
- [databend / databend-binaries](07-databend-binaries.md) · `dependencies` · `src/query/service`
- [databend / databend-binaries](07-databend-binaries.md) · `dev-dependencies` · `src/query/service`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/query/service`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dev-dependencies` · `src/query/service`

## Source coverage

This directory contains 1005 tracked paths outside nested package directories. The index found declarations in 990. The following files have the most matches. Counts include fields and test helpers.

- `src/query/service/src/physical_plans/physical_recluster_range.rs` · 224 matches
- `src/query/service/src/pipelines/processors/transforms/aggregator/transform_count_distinct.rs` · 217 matches
- `src/query/service/src/sessions/query_ctx_shared.rs` · 189 matches
- `src/query/service/src/interpreters/mod.rs` · 185 matches

## Read the implementation

Source `databend/src/query/service/src/lib.rs:47`

```rs
pub mod auth;
pub mod builtin;
pub mod catalogs;
pub mod clusters;
```

Source `databend/src/query/service/src/lib.rs:51`

```rs
pub mod databases;
pub mod ee_features;
pub mod history_tables;
pub mod interpreters;
```

Source `databend/src/query/service/src/lib.rs:55`

```rs
pub mod locks;
pub mod pipelines;
pub mod schedulers;
pub mod servers;
```

## Verification

Start with `src/query/service/tests/it/auth.rs`, `src/query/service/tests/it/catalogs/database_catalog.rs`, `src/query/service/tests/it/catalogs/immutable_catalogs.rs`, `src/query/service/tests/it/catalogs/mod.rs`.

**Change impact.** Check the contract in `databend-bendsave` when changing `databend-query`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](63-databend-common-settings.md)
