# databend-meta-storage-types

Types that databend-meta writes to disk, separate from the in-memory types

Source `databend-meta/crates/server/storage-types/Cargo.toml:1`. This page covers `crates/server/storage-types` at `84ad247d07af`.

## Where the code lives

`crates/server/storage-types/src/lib.rs`, `crates/server/storage-types/src/cmd.rs`, `crates/server/storage-types/src/node.rs`, `crates/server/storage-types/src/vote.rs`, `crates/server/storage-types/src/seq_v.rs`, `crates/server/storage-types/src/expire.rs`.

Selected declarations and module names in source order include `kv_transaction`, `cmd`, `expire`, `kv_meta`, `log_entry`, `log_id`, `match_seq`, `membership`, `meta_spec`, `node`, `seq_v`, `sys_data`, `txn_request`, `upsert_kv`, `vote`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/server/storage-types"] --> N2["Cargo.toml"] --> N3["databend-meta-storage-types"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta-types`.

Other manifests here that declare this name include `databend-meta-raft-log`, `databend-meta`, `databend-meta-sled-store`, `databend-meta-snapshot-db`, `databend-meta-store-compat`.

Declared dependencies include `databend-meta-types`, `serde`, `state-machine-api`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-raft-log"] --> N1["databend-meta-storage-types"] --> N2["databend-meta-types"]
```

## Read the implementation

Source `databend-meta/crates/server/storage-types/src/lib.rs:26`

```rs
mod cmd;
mod expire;
mod kv_meta;
pub mod kv_transaction;
```

Source `databend-meta/crates/server/storage-types/src/lib.rs:30`

```rs
mod log_entry;
mod log_id;
mod match_seq;
mod membership;
```

Source `databend-meta/crates/server/storage-types/src/lib.rs:34`

```rs
mod meta_spec;
mod node;
mod seq_v;
mod sys_data;
```

## Verification

Start with `crates/server/storage-types/src/conversion_test.rs`, `crates/server/storage-types/src/meta_spec.rs`, `crates/server/storage-types/src/other_versions_test.rs`.

**Change impact.** Check the contract in `databend-meta-raft-log` when changing `databend-meta-storage-types`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](27-databend-meta-store-compat.md)
