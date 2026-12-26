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
