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
