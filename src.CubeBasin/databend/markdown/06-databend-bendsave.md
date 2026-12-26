# databend-bendsave

databend backup and restore tools

Source `databend/src/bendsave/Cargo.toml:1`. This page covers `src/bendsave` at `7b08e8480d1c`.

## Where the code lives

`src/bendsave/src/lib.rs`, `src/bendsave/src/main.rs`, `src/bendsave/src/utils.rs`, `src/bendsave/src/backup.rs`, `src/bendsave/src/restore.rs`, `src/bendsave/src/storage.rs`.

Selected declarations and module names in source order include `utils`, `backup`, `restore`, `storage_copy`, `backup_meta`, `restore_meta`, `load_query_config`, `load_query_storage`, `load_meta_config`, `init_query`, `verify_query_license`, `load_databend_meta`, `load_bendsave_storage`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/bendsave"] --> N2["Cargo.toml"] --> N3["databend-bendsave"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-catalog`, `databend-common-config`, `databend-common-license`, `databend-common-meta-control`, `databend-common-storage`, `databend-common-users`, `databend-common-version`, `databend-enterprise-query`, `databend-meta-cli-config`, `databend-meta-runtime`, `databend-query`.

Declared dependencies include `databend-common-base`, `databend-common-catalog`, `databend-common-config`, `databend-common-license`, `databend-common-meta-control`, `databend-common-storage`, `databend-common-users`, `databend-common-version`, `databend-enterprise-query`, `databend-meta`, `databend-meta-cli-config`, `databend-meta-client`, `databend-meta-runtime`, `databend-query`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-bendsave"] --> N1["databend-common-base"]
```

## Read the implementation

Source `databend/src/bendsave/src/lib.rs:17`

```rs
mod storage;
pub mod utils;

mod backup;
```

Source `databend/src/bendsave/src/main.rs:15`

```rs
use anyhow::Result;
use clap::Parser;
use clap::Subcommand;
use databend_bendsave::backup;
```

Source `databend/src/bendsave/src/utils.rs:15`

```rs
use anyhow::Result;
use futures::SinkExt;
use futures::StreamExt;
use log::info;
```

## Verification

Start with `src/bendsave/tests/fixtures/databend_meta_config.toml`, `src/bendsave/tests/fixtures/databend_query_config.toml`.

**Integration check.** Resolve `databend-common-base` in the environment that builds `databend-bendsave`. Record the version before comparing results across deployments.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](07-databend-binaries.md)
