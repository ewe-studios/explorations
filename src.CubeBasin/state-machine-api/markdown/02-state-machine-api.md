# state-machine-api

This Rust interface defines the state operations a storage implementation must supply. It separates normal keys from expiration bookkeeping.

Source `state-machine-api/Cargo.toml:1`. This page covers `.` at `c8fa356e111d`.

## Where the code lives

`src/lib.rs`, `src/kv_meta.rs`, `src/user_key.rs`, `src/time_util.rs`, `src/expire_key.rs`, `src/expire_value.rs`.

Selected declarations and module names in source order include `time_util`, `expire_key`, `expire_value`, `kv_meta`, `map_api`, `state_machine_api`, `user_key`, `SeqV`, `MetaValue`, `KVMeta`.


```mermaid
flowchart TD
    N0["state-machine-api source tree"] --> N1["Root"] --> N2["Cargo.toml"] --> N3["state-machine-api"]
```

## Dependency boundary

Declared dependencies include `async-trait`, `display-more`, `map-api`, `serde`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["state-machine-api"] --> N1["async-trait"]
```

## Read the implementation

Source `state-machine-api/src/lib.rs:15`

```rs
mod expire_key;
mod expire_value;
mod kv_meta;
mod state_machine_api;
```

Source `state-machine-api/src/kv_meta.rs:15`

```rs
use std::fmt;
use std::time::Duration;

use display_more::DisplayUnixTimeStampExt;
```

Source `state-machine-api/src/lib.rs:19`

```rs
pub mod time_util;
mod user_key;

pub use expire_key::ExpireKey;
```

## Verification

**Integration check.** Resolve `async-trait` in the environment that builds `state-machine-api`. Record the version before comparing results across deployments.

## Continue

[state-machine-api](00-overview.md) · [Local index](README.md) · [Next chapter](01-architecture.md)
