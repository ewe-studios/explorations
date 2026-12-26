# databend-meta-snapshot-db

Rotbl-backed on-disk snapshot database for the raft state machine

Source `databend-meta/crates/server/snapshot-db/Cargo.toml:1`. This page covers `crates/server/snapshot-db` at `84ad247d07af`.

## Where the code lives

`crates/server/snapshot-db/src/lib.rs`, `crates/server/snapshot-db/src/map_api.rs`, `crates/server/snapshot-db/src/golden_test.rs`, `crates/server/snapshot-db/src/rotbl_codec.rs`, `crates/server/snapshot-db/src/read_at_seq_db.rs`, `crates/server/snapshot-db/src/key_spaces_impl.rs`.

Selected declarations and module names in source order include `map_api`, `persisted_codec`, `rotbl_codec`, `read_at_seq_db`, `Snapshot`, `DB`, `DBStat`, `MapKeyPrefix`, `MapKeyEncode`, `MapKeyDecode`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/server/snapshot-db"] --> N2["Cargo.toml"] --> N3["databend-meta-snapshot-db"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta-storage-types`, `databend-meta-types`.

Other manifests here that declare this name include `databend-meta-leveled-store`, `databend-meta`, `databend-meta-snapshot-store`, `databend-meta-state-machine`, `databend-meta-store-compat`.

Declared dependencies include `bincode`, `databend-meta-storage-types`, `databend-meta-types`, `futures-util`, `log`, `map-api`, `openraft`, `rotbl`, `seq-marked`, `serde_json`, `state-machine-api`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-leveled-store"] --> N1["databend-meta-snapshot-db"] --> N2["bincode"]
```

## Read the implementation

Source `databend-meta/crates/server/snapshot-db/src/lib.rs:17`

```rs
mod key_spaces_impl;
pub mod map_api;
pub mod persisted_codec;
mod read_at_seq_db;
```

Source `databend-meta/crates/server/snapshot-db/src/lib.rs:21`

```rs
pub mod rotbl_codec;
mod rotbl_meta_value_impl;
mod rotbl_seq_data_impl;
mod rotbl_seq_mark_impl;
```

Source `databend-meta/crates/server/snapshot-db/src/lib.rs:25`

```rs
mod rotbl_sys_data_impl;

#[cfg(test)]
mod golden_test;
```

## Verification

Start with `crates/server/snapshot-db/src/golden_test.rs`.

**Change impact.** Check the contract in `databend-meta-leveled-store` when changing `databend-meta-snapshot-db`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](24-databend-meta-snapshot-store.md)
