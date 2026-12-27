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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-grpc](20-databend-common-grpc.md) · `dependencies` · `src/common/grpc`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-tracing](29-databend-common-tracing.md) · `dependencies` · `src/common/tracing`

### Manifests that reference this package

- [databend / databend-bendsave](06-databend-bendsave.md) · `dependencies` · `src/query/config`
- [databend / databend-binaries](07-databend-binaries.md) · `dependencies` · `src/query/config`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/config`
- [databend / databend-common-settings](63-databend-common-settings.md) · `dependencies` · `src/query/config`
- [databend / databend-common-sql-test-support](76-databend-common-sql-test-support.md) · `dependencies` · `src/query/config`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/config`
- [databend / databend-common-storages-factory](78-databend-common-storages-factory.md) · `dependencies` · `src/query/config`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/query/config`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/query/config`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/query/config`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/query/config`
- [databend / databend-meta-cli-config](37-databend-meta-cli-config.md) · `dependencies` · `src/query/config`
- [databend / databend-query-script-udf-support](61-databend-query-script-udf-support.md) · `dependencies` · `src/query/config`
- [databend / databend-query-task-support](66-databend-query-task-support.md) · `dependencies` · `src/query/config`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/config`
- [databend / databend-storages-common-cache](89-databend-storages-common-cache.md) · `dependencies` · `src/query/config`

## Source coverage

This directory contains 14 tracked paths outside nested package directories. The index found declarations in 13. The following files have the most matches. Counts include fields and test helpers.

- `src/query/config/src/config.rs` · 459 matches
- `src/query/config/src/inner.rs` · 52 matches
- `src/query/config/src/retired_cli.rs` · 41 matches
- `src/query/config/src/mask.rs` · 16 matches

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
