# databend-meta-sled-store

Sled store backend for raft state machine

Source `databend-meta/crates/server/sled-store/Cargo.toml:1`. This page covers `crates/server/sled-store` at `84ad247d07af`.

## Where the code lives

`crates/server/sled-store/src/lib.rs`, `crates/server/sled-store/src/db.rs`, `crates/server/sled-store/src/sled_tree.rs`, `crates/server/sled-store/src/sled_serde.rs`, `crates/server/sled-store/src/bytes_error.rs`, `crates/server/sled-store/src/sled_key_space.rs`.

Selected declarations and module names in source order include `bytes_error`, `db`, `sled`, `sled_key_space`, `sled_serde`, `sled_tree`, `init_get_sled_db`, `drop_sled_db`, `SledTree`, `AsKeySpace`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/server/sled-store"] --> N2["Cargo.toml"] --> N3["databend-meta-sled-store"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta-storage-types`.

Other manifests here that declare this name include `databend-meta`, `databend-meta-store-compat`.

Declared dependencies include `anyerror`, `byteorder`, `databend-meta-storage-types`, `fastrace`, `log`, `serde`, `serde_json`, `sled`, `tempfile`, `thiserror`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta"] --> N1["databend-meta-sled-store"] --> N2["anyerror"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend-meta / databend-meta-storage-types](26-databend-meta-storage-types.md) · `dependencies` · `crates/server/storage-types`

### Manifests that reference this package

- [databend-meta / databend-meta-store-compat](27-databend-meta-store-compat.md) · `dependencies` · `crates/server/sled-store`
- [databend-meta / databend-meta](21-databend-meta.md) · `dependencies` · `crates/server/sled-store`

## Source coverage

This directory contains 8 tracked paths outside nested package directories. The index found declarations in 6. The following files have the most matches. Counts include fields and test helpers.

- `crates/server/sled-store/src/sled_tree.rs` · 14 matches
- `crates/server/sled-store/src/sled_serde.rs` · 13 matches
- `crates/server/sled-store/src/db.rs` · 10 matches
- `crates/server/sled-store/src/sled_key_space.rs` · 8 matches

## Read the implementation

Source `databend-meta/crates/server/sled-store/src/lib.rs:20`

```rs
pub use bytes_error::SledBytesError;
pub use db::drop_sled_db;
pub use db::init_get_sled_db;
pub use sled::IVec;
```

Source `databend-meta/crates/server/sled-store/src/db.rs:19`

```rs
use std::sync::Arc;
use std::sync::LazyLock;
use std::sync::Mutex;
```

Source `databend-meta/crates/server/sled-store/src/sled_tree.rs:15`

```rs
use std::fmt::Display;
use std::io;
use std::marker::PhantomData;
```

## Verification

**Change impact.** Check the contract in `databend-meta` when changing `databend-meta-sled-store`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](23-databend-meta-snapshot-db.md)
