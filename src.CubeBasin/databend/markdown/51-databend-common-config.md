# databend-common-config

Defines configuration for the query service.

Source `databend/src/query/config/Cargo.toml:1`. This page covers `src/query/config` at `7b08e8480d1c`.

## Where the code lives

`src/query/config/src/lib.rs`, `src/query/config/src/mask.rs`, `src/query/config/src/toml.rs`, `src/query/config/src/inner.rs`, `src/query/config/src/config.rs`, `src/query/config/src/global.rs`.

Selected declarations and module names in source order include `builtin`, `config`, `global`, `inner`, `retired_cli`, `TomlIgnored`, `super`, `InnerConfig`, `default_server_memory_limit`, `QueryConfig`, `SpillConfig`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/config"] --> N2["Cargo.toml"] --> N3["databend-common-config"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-exception`, `databend-common-grpc`, `databend-common-meta-app`, `databend-common-storage`, `databend-common-tracing`.

Other manifests here that declare this name include `databend-bendsave`, `databend-binaries`, `databend-meta-cli-config`, `databend-common-catalog`, `databend-enterprise-query`, `databend-query-script-udf-support`, `databend-query`, `databend-common-settings`, `databend-common-sql`, `databend-common-sql-test-support`, `databend-storages-common-cache`, `databend-common-storages-factory`, `databend-common-storages-fuse`, `databend-common-storages-system`, `databend-query-task-support`, `databend-common-users`.

Declared dependencies include `anyhow`, `clap`, `databend-base`, `databend-common-base`, `databend-common-exception`, `databend-common-grpc`, `databend-common-meta-app`, `databend-common-storage`, `databend-common-tracing`, `databend-meta-client`, `log`, `serde`, `serde_ignored`, `serde_with`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-bendsave"] --> N1["databend-common-config"] --> N2["anyhow"]
```

## Read the implementation

Source `databend/src/query/config/src/lib.rs:18`

```rs
mod builtin;

/// Config mods provide config support.
///
```

Source `databend/src/query/config/src/mask.rs:15`

```rs
use crate::Config;
use crate::StorageConfig;
use crate::config::AzblobStorageConfig;
use crate::config::CosStorageConfig;
```

Source `databend/src/query/config/src/lib.rs:32`

```rs
mod config;
mod global;
mod inner;
mod mask;
```

## Verification

Start with `src/query/config/tests/it/disk_cache.rs`, `src/query/config/tests/it/main.rs`, `src/query/config/tests/it/meta_service_caches.rs`, `src/query/config/tests/it/python_udf.rs`.

**Change impact.** Check the contract in `databend-bendsave` when changing `databend-common-config`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](52-databend-common-datavalues.md)
