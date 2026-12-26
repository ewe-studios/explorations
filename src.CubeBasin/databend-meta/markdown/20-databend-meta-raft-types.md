# databend-meta-raft-types

Types that meta nodes send each other, as raft protobuf and JSON, separate from the in-memory types

Source `databend-meta/crates/server/raft-types/Cargo.toml:1`. This page covers `crates/server/raft-types` at `84ad247d07af`.

## Where the code lives

`crates/server/raft-types/src/lib.rs`, `crates/server/raft-types/build.rs`, `crates/server/raft-types/src/cmd.rs`, `crates/server/raft-types/src/node.rs`, `crates/server/raft-types/src/seq_v.rs`, `crates/server/raft-types/src/change.rs`.

Selected declarations and module names in source order include `kv_transaction`, `txn_reply`, `append_entries`, `applied_state`, `change`, `cmd`, `forward`, `kv_meta`, `log_entry`, `log_id`, `match_seq`, `membership`, `meta_api_error`, `meta_spec`, `node`, `openraft_error`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/server/raft-types"] --> N2["Cargo.toml"] --> N3["databend-meta-raft-types"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta-types`.

Other manifests here that declare this name include `databend-meta-test-harness`, `databend-meta`, `databend-meta-snapshot-store`.

Declared dependencies include `anyerror`, `databend-meta-types`, `log`, `openraft`, `prost`, `serde`, `serde_json`, `tonic`, `tonic-prost`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-test-harness"] --> N1["databend-meta-raft-types"] --> N2["anyerror"]
```

## Read the implementation

Source `databend-meta/crates/server/raft-types/src/lib.rs:42`

```rs
mod append_entries;
mod applied_state;
mod change;
mod cmd;
```

Source `databend-meta/crates/server/raft-types/src/lib.rs:46`

```rs
mod forward;
mod kv_meta;
pub mod kv_transaction;
mod log_entry;
```

Source `databend-meta/crates/server/raft-types/src/lib.rs:50`

```rs
mod log_id;
mod match_seq;
mod membership;
mod meta_api_error;
```

## Verification

Start with `crates/server/raft-types/src/conversion_test.rs`, `crates/server/raft-types/src/golden_test.rs`, `crates/server/raft-types/src/meta_spec.rs`, `crates/server/raft-types/src/other_versions_test.rs`.

**Change impact.** Check the contract in `databend-meta-test-harness` when changing `databend-meta-raft-types`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](21-databend-meta.md)
