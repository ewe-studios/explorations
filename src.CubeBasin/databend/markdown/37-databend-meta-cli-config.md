# databend-meta-cli-config

CLI config parsing for databend-meta

Source `databend/src/meta/cli-config/Cargo.toml:1`. This page covers `src/meta/cli-config` at `7b08e8480d1c`.

## Where the code lives

`src/meta/cli-config/src/lib.rs`.

Selected declarations and module names in source order include `GrpcAuthConfig`, `GrpcCredential`, `AdminAuthConfig`, `AdminToken`, `Config`, `MetaConfig`, `RaftConfig`, `LogConfig`, `FileLogConfig`, `StderrLogConfig`, `StorageLogConfig`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/meta/cli-config"] --> N2["Cargo.toml"] --> N3["databend-meta-cli-config"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-config`, `databend-common-storage`, `databend-common-tracing`, `databend-common-version`, `databend-meta-ver`.

Other manifests here that declare this name include `databend-bendsave`, `databend-meta-binaries`.

Declared dependencies include `clap`, `serde`, `serfig`, `databend-common-config`, `databend-common-storage`, `databend-common-tracing`, `databend-common-version`, `databend-meta`, `databend-meta-ver`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-bendsave"] --> N1["databend-meta-cli-config"] --> N2["clap"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-config](51-databend-common-config.md) · `dependencies` · `src/query/config`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-tracing](29-databend-common-tracing.md) · `dependencies` · `src/common/tracing`
- [databend / databend-common-version](31-databend-common-version.md) · `dependencies` · `src/common/version`
- [databend / databend-meta-ver](47-databend-meta-ver.md) · `dependencies` · `src/meta/ver`

### Manifests that reference this package

- [databend / databend-bendsave](06-databend-bendsave.md) · `dependencies` · `src/meta/cli-config`
- [databend / databend-meta-binaries](36-databend-meta-binaries.md) · `dependencies` · `src/meta/cli-config`

## Source coverage

This directory contains 2 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `src/meta/cli-config/src/lib.rs` · 128 matches

## Read the implementation

Source `databend/src/meta/cli-config/src/lib.rs:23`

```rs
use std::env;
use std::net::SocketAddr;
use std::sync::LazyLock;
```

Source `databend/src/meta/cli-config/src/lib.rs:27`

```rs
use clap::ArgAction;
use clap::Args;
use clap::Parser;
use databend_common_config::StorageConfig;
```

Source `databend/src/meta/cli-config/src/lib.rs:31`

```rs
use databend_common_storage::StorageConfig as InnerStorageConfig;
use databend_common_tracing::CONFIG_DEFAULT_LOG_LEVEL;
use databend_common_tracing::Config as InnerLogConfig;
use databend_common_tracing::FileConfig as InnerFileLogConfig;
```

## Verification

**Change impact.** Check the contract in `databend-bendsave` when changing `databend-meta-cli-config`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](38-databend-common-meta-control.md)
