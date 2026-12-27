# databend-meta-leveled-store

Multi-level MVCC key-value engine

Source `databend-meta/crates/server/leveled-store/Cargo.toml:1`. This page covers `crates/server/leveled-store` at `84ad247d07af`.

## Where the code lives

`crates/server/leveled-store/src/lib.rs`, `crates/server/leveled-store/src/util.rs`, `crates/server/leveled-store/src/map_api.rs`, `crates/server/leveled-store/src/sys_data.rs`, `crates/server/leveled-store/src/db_builder.rs`, `crates/server/leveled-store/src/level_index.rs`.

Selected declarations and module names in source order include `db_builder`, `immutable`, `immutable_levels`, `level`, `level_index`, `leveled_map`, `map_api`, `mvcc`, `persisted_codec`, `rotbl_codec`, `sys_data`, `sys_data_api`, `util`, `testing_data`, `immutable_data`, `add_cooperative_yielding`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/server/leveled-store"] --> N2["Cargo.toml"] --> N3["databend-meta-leveled-store"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta-snapshot-db`, `databend-meta-types`.

Other manifests here that declare this name include `databend-meta`, `databend-meta-snapshot-store`, `databend-meta-state-machine`, `databend-meta-store-compat`.

Declared dependencies include `anyhow`, `async-trait`, `databend-base`, `databend-meta-snapshot-db`, `databend-meta-types`, `display-more`, `futures`, `futures-async-stream`, `futures-util`, `log`, `map-api`, `maplit`, `openraft`, `rotbl`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta"] --> N1["databend-meta-leveled-store"] --> N2["anyhow"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend-meta / databend-meta-snapshot-db](23-databend-meta-snapshot-db.md) · `dependencies` · `crates/server/snapshot-db`
- [databend-meta / databend-meta-types](28-databend-meta-types.md) · `dependencies` · `crates/server/types`

### Manifests that reference this package

- [databend-meta / databend-meta-snapshot-store](24-databend-meta-snapshot-store.md) · `dependencies` · `crates/server/leveled-store`
- [databend-meta / databend-meta-state-machine](25-databend-meta-state-machine.md) · `dependencies` · `crates/server/leveled-store`
- [databend-meta / databend-meta-state-machine](25-databend-meta-state-machine.md) · `dev-dependencies` · `crates/server/leveled-store`
- [databend-meta / databend-meta-store-compat](27-databend-meta-store-compat.md) · `dependencies` · `crates/server/leveled-store`
- [databend-meta / databend-meta-store-compat](27-databend-meta-store-compat.md) · `dev-dependencies` · `crates/server/leveled-store`
- [databend-meta / databend-meta](21-databend-meta.md) · `dependencies` · `crates/server/leveled-store`

## Source coverage

This directory contains 39 tracked paths outside nested package directories. The index found declarations in 36. The following files have the most matches. Counts include fields and test helpers.

- `crates/server/leveled-store/src/leveled_map/map.rs` · 33 matches
- `crates/server/leveled-store/src/immutable_data/mod.rs` · 19 matches
- `crates/server/leveled-store/src/level/mod.rs` · 18 matches
- `crates/server/leveled-store/src/immutable_levels/mod.rs` · 18 matches

## Read the implementation

Source `databend-meta/crates/server/leveled-store/src/lib.rs:28`

```rs
pub mod db_builder;
pub mod immutable;
pub mod immutable_levels;
pub mod level;
```

Source `databend-meta/crates/server/leveled-store/src/util.rs:15`

```rs
use std::fmt;
use std::io;

use futures::Stream;
```

Source `databend-meta/crates/server/leveled-store/src/map_api.rs:15`

```rs
use std::io;

pub use databend_meta_snapshot_db::MapKeyDecode;
pub use databend_meta_snapshot_db::MapKeyEncode;
```

## Verification

Start with `crates/server/leveled-store/src/db_scoped_seq_bounded_read_test.rs`, `crates/server/leveled-store/src/leveled_map/leveled_map_test.rs`.

**Change impact.** Check the contract in `databend-meta` when changing `databend-meta-leveled-store`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](17-databend-meta-metrics.md)
