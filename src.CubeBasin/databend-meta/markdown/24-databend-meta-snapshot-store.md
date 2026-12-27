# databend-meta-snapshot-store

On-disk snapshot files: building, shipping and loading

Source `databend-meta/crates/server/snapshot-store/Cargo.toml:1`. This page covers `crates/server/snapshot-store` at `84ad247d07af`.

## Where the code lives

`crates/server/snapshot-store/src/lib.rs`, `crates/server/snapshot-store/src/error.rs`, `crates/server/snapshot-store/src/store.rs`, `crates/server/snapshot-store/src/writer.rs`, `crates/server/snapshot-store/src/received.rs`, `crates/server/snapshot-store/src/receiver.rs`.

Selected declarations and module names in source order include `open_snapshot`, `received`, `receiver`, `snapshot_loader`, `write_entry`, `writer_stat`, `error`, `snapshot_id`, `store`, `writer`, `SnapshotStoreError`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/server/snapshot-store"] --> N2["Cargo.toml"] --> N3["databend-meta-snapshot-store"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta-leveled-store`, `databend-meta-raft-config`, `databend-meta-raft-types`, `databend-meta-runtime-api`, `databend-meta-snapshot-db`, `databend-meta-types`.

Other manifests here that declare this name include `databend-meta`, `databend-meta-state-machine`, `databend-meta-store-compat`.

Declared dependencies include `databend-meta-leveled-store`, `databend-meta-raft-config`, `databend-meta-raft-types`, `databend-meta-runtime-api`, `databend-meta-snapshot-db`, `databend-meta-types`, `futures`, `futures-util`, `log`, `openraft`, `rotbl`, `serde`, `serde_json`, `thiserror`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta"] --> N1["databend-meta-snapshot-store"] --> N2["databend-meta-leveled-store"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend-meta / databend-meta-leveled-store](16-databend-meta-leveled-store.md) · `dependencies` · `crates/server/leveled-store`
- [databend-meta / databend-meta-raft-config](18-databend-meta-raft-config.md) · `dependencies` · `crates/server/raft-config`
- [databend-meta / databend-meta-raft-types](20-databend-meta-raft-types.md) · `dependencies` · `crates/server/raft-types`
- [databend-meta / databend-meta-runtime-api](11-databend-meta-runtime-api.md) · `dependencies` · `crates/common/runtime-api`
- [databend-meta / databend-meta-snapshot-db](23-databend-meta-snapshot-db.md) · `dependencies` · `crates/server/snapshot-db`
- [databend-meta / databend-meta-types](28-databend-meta-types.md) · `dependencies` · `crates/server/types`

### Manifests that reference this package

- [databend-meta / databend-meta-state-machine](25-databend-meta-state-machine.md) · `dependencies` · `crates/server/snapshot-store`
- [databend-meta / databend-meta-store-compat](27-databend-meta-store-compat.md) · `dependencies` · `crates/server/snapshot-store`
- [databend-meta / databend-meta](21-databend-meta.md) · `dependencies` · `crates/server/snapshot-store`

## Source coverage

This directory contains 13 tracked paths outside nested package directories. The index found declarations in 12. The following files have the most matches. Counts include fields and test helpers.

- `crates/server/snapshot-store/src/store_test.rs` · 20 matches
- `crates/server/snapshot-store/src/receiver.rs` · 19 matches
- `crates/server/snapshot-store/src/store.rs` · 16 matches
- `crates/server/snapshot-store/src/snapshot_id.rs` · 12 matches

## Read the implementation

Source `databend-meta/crates/server/snapshot-store/src/lib.rs:25`

```rs
mod error;
mod snapshot_id;
mod store;
mod writer;
```

Source `databend-meta/crates/server/snapshot-store/src/error.rs:15`

```rs
use std::fmt::Display;
use std::io;

use databend_meta_types::raft_types::ErrorSubject;
```

Source `databend-meta/crates/server/snapshot-store/src/lib.rs:30`

```rs
pub mod open_snapshot;
pub mod received;
pub mod receiver;
pub mod snapshot_loader;
```

## Verification

Start with `crates/server/snapshot-store/src/store_test.rs`.

**Change impact.** Check the contract in `databend-meta` when changing `databend-meta-snapshot-store`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](25-databend-meta-state-machine.md)
