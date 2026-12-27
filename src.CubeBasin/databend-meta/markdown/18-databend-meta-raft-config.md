# databend-meta-raft-config

Node configuration and on-disk format versioning

Source `databend-meta/crates/server/raft-config/Cargo.toml:1`. This page covers `crates/server/raft-config` at `84ad247d07af`.

## Where the code lives

`crates/server/raft-config/src/lib.rs`, `crates/server/raft-config/src/config.rs`, `crates/server/raft-config/src/header.rs`, `crates/server/raft-config/src/secret.rs`, `crates/server/raft-config/src/data_dir.rs`, `crates/server/raft-config/src/snapshot_config.rs`.

Selected declarations and module names in source order include `config`, `data_dir`, `data_version`, `header`, `meta_startup_error`, `secret`, `snapshot_config`, `state_machine_features`, `RaftConfig`, `get_default_raft_advertise_host`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/server/raft-config"] --> N2["Cargo.toml"] --> N3["databend-meta-raft-config"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta-runtime-api`, `databend-meta-types`.

Other manifests here that declare this name include `databend-meta`, `databend-meta-snapshot-store`, `databend-meta-state-machine`, `databend-meta-store-compat`.

Declared dependencies include `anyerror`, `databend-meta-runtime-api`, `databend-meta-types`, `hostname`, `log`, `maplit`, `openraft`, `raft-log`, `rotbl`, `semver`, `serde`, `serde_json`, `strum`, `strum_macros`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta"] --> N1["databend-meta-raft-config"] --> N2["anyerror"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend-meta / databend-meta-runtime-api](11-databend-meta-runtime-api.md) · `dependencies` · `crates/common/runtime-api`
- [databend-meta / databend-meta-types](28-databend-meta-types.md) · `dependencies` · `crates/server/types`

### Manifests that reference this package

- [databend-meta / databend-meta-snapshot-store](24-databend-meta-snapshot-store.md) · `dependencies` · `crates/server/raft-config`
- [databend-meta / databend-meta-state-machine](25-databend-meta-state-machine.md) · `dependencies` · `crates/server/raft-config`
- [databend-meta / databend-meta-store-compat](27-databend-meta-store-compat.md) · `dependencies` · `crates/server/raft-config`
- [databend-meta / databend-meta](21-databend-meta.md) · `dependencies` · `crates/server/raft-config`

## Source coverage

This directory contains 13 tracked paths outside nested package directories. The index found declarations in 12. The following files have the most matches. Counts include fields and test helpers.

- `crates/server/raft-config/src/config.rs` · 58 matches
- `crates/server/raft-config/tests/it/config.rs` · 24 matches
- `crates/server/raft-config/src/snapshot_config.rs` · 17 matches
- `crates/server/raft-config/src/data_version/mod.rs` · 16 matches

## Read the implementation

Source `databend-meta/crates/server/raft-config/src/lib.rs:21`

```rs
pub mod config;
pub mod data_dir;
pub mod data_version;
pub mod header;
```

Source `databend-meta/crates/server/raft-config/src/config.rs:17`

```rs
use std::io;
use std::net::Ipv4Addr;
use std::path::Path;
use std::time::Duration;
```

Source `databend-meta/crates/server/raft-config/src/lib.rs:25`

```rs
pub mod meta_startup_error;
pub mod secret;
pub mod snapshot_config;
mod state_machine_features;
```

## Verification

Start with `crates/server/raft-config/tests/it/config.rs`, `crates/server/raft-config/tests/it/main.rs`.

**Change impact.** Check the contract in `databend-meta` when changing `databend-meta-raft-config`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](19-databend-meta-raft-log.md)
