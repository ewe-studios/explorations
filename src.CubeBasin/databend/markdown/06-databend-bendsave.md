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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-config](51-databend-common-config.md) · `dependencies` · `src/query/config`
- [databend / databend-common-license](24-databend-common-license.md) · `dependencies` · `src/common/license`
- [databend / databend-common-meta-control](38-databend-common-meta-control.md) · `dependencies` · `src/meta/control`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/query/users`
- [databend / databend-common-version](31-databend-common-version.md) · `dependencies` · `src/common/version`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/query/ee`
- [databend / databend-meta-cli-config](37-databend-meta-cli-config.md) · `dependencies` · `src/meta/cli-config`
- [databend / databend-meta-runtime](43-databend-meta-runtime.md) · `dependencies` · `src/meta/runtime`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/service`

## Source coverage

This directory contains 10 tracked paths outside nested package directories. The index found declarations in 6. The following files have the most matches. Counts include fields and test helpers.

- `src/bendsave/src/storage.rs` · 8 matches
- `src/bendsave/src/main.rs` · 6 matches
- `src/bendsave/src/lib.rs` · 4 matches
- `src/bendsave/src/utils.rs` · 2 matches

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
