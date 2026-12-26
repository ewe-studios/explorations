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
