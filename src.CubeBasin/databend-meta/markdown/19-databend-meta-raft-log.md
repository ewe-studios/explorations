# databend-meta-raft-log

WAL-backed raft log

Source `databend-meta/crates/server/raft-log/Cargo.toml:1`. This page covers `crates/server/raft-log` at `84ad247d07af`.

## Where the code lives

`crates/server/raft-log/src/lib.rs`, `crates/server/raft-log/src/util.rs`, `crates/server/raft-log/src/store.rs`, `crates/server/raft-log/src/io_desc.rs`, `crates/server/raft-log/src/callback.rs`, `crates/server/raft-log/src/io_phase.rs`.

Selected declarations and module names in source order include `callback`, `callback_data`, `codec_wrapper`, `io_desc`, `io_phase`, `log_store_meta`, `raft_log_io_error`, `raft_log_types`, `store`, `util`, `RaftLog`, `RaftLogConfig`, `RaftLogStat`, `blocking_flush`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/server/raft-log"] --> N2["Cargo.toml"] --> N3["databend-meta-raft-log"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta-storage-types`, `databend-meta-types`.

Other manifests here that declare this name include `databend-meta-metrics`, `databend-meta`, `databend-meta-store-compat`.

Declared dependencies include `anyerror`, `databend-meta-storage-types`, `databend-meta-types`, `deepsize`, `display-more`, `fastrace`, `itertools`, `log`, `openraft`, `raft-log`, `rmp-serde`, `serde`, `thiserror`, `tokio`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-metrics"] --> N1["databend-meta-raft-log"] --> N2["anyerror"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend-meta / databend-meta-storage-types](26-databend-meta-storage-types.md) · `dependencies` · `crates/server/storage-types`
- [databend-meta / databend-meta-types](28-databend-meta-types.md) · `dependencies` · `crates/server/types`
- [databend-meta / databend-meta-types](28-databend-meta-types.md) · `dev-dependencies` · `crates/server/types`

### Manifests that reference this package

- [databend-meta / databend-meta-metrics](17-databend-meta-metrics.md) · `dependencies` · `crates/server/raft-log`
- [databend-meta / databend-meta-store-compat](27-databend-meta-store-compat.md) · `dependencies` · `crates/server/raft-log`
- [databend-meta / databend-meta](21-databend-meta.md) · `dependencies` · `crates/server/raft-log`

## Source coverage

This directory contains 20 tracked paths outside nested package directories. The index found declarations in 15. The following files have the most matches. Counts include fields and test helpers.

- `crates/server/raft-log/src/io_desc.rs` · 32 matches
- `crates/server/raft-log/src/codec_wrapper.rs` · 23 matches
- `crates/server/raft-log/src/lib.rs` · 16 matches
- `crates/server/raft-log/src/impl_raft_log_storage.rs` · 14 matches

## Read the implementation

Source `databend-meta/crates/server/raft-log/src/lib.rs:24`

```rs
pub mod callback;
pub mod callback_data;
pub mod codec_wrapper;
pub mod io_desc;
```

Source `databend-meta/crates/server/raft-log/src/util.rs:15`

```rs
use std::io;

use raft_log::api::raft_log_writer::RaftLogWriter;
use tokio::sync::oneshot;
```

Source `databend-meta/crates/server/raft-log/src/lib.rs:28`

```rs
pub mod io_phase;
pub mod log_store_meta;
pub mod raft_log_io_error;
pub mod raft_log_types;
```

## Verification

Start with `crates/server/raft-log/src/golden_test.rs`, `crates/server/raft-log/tests/it/log_store_recovery.rs`, `crates/server/raft-log/tests/it/main.rs`.

**Change impact.** Check the contract in `databend-meta-metrics` when changing `databend-meta-raft-log`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](20-databend-meta-raft-types.md)
