# databend-meta-types

This crate defines data types used in meta data storage service.

Source `databend-meta/crates/server/types/Cargo.toml:1`. This page covers `crates/server/types` at `84ad247d07af`.

## Where the code lives

`crates/server/types/src/lib.rs`, `crates/server/types/src/cluster.rs`, `crates/server/types/src/sys_data.rs`, `crates/server/types/src/raft_types.rs`, `crates/server/types/src/applied_state.rs`, `crates/server/types/src/cascade_check.rs`.

Selected declarations and module names in source order include `cmd`, `errors`, `kv_transaction`, `raft_types`, `sys_data`, `txn_request`, `testing`, `anyerror`, `applied_state`, `cascade_check`, `cluster`, `databend_meta_base`, `log_entry`, `map_api`, `match_seq`, `state_machine_api`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/server/types"] --> N2["Cargo.toml"] --> N3["databend-meta-types"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta-base`.

Other manifests here that declare this name include `databend-meta-test-harness`, `databend-meta-grpc-types`, `databend-meta-leveled-store`, `databend-meta-metrics`, `databend-meta-raft-config`, `databend-meta-raft-log`, `databend-meta-raft-types`, `databend-meta`, `databend-meta-snapshot-db`, `databend-meta-snapshot-store`, `databend-meta-state-machine`, `databend-meta-storage-types`, `databend-meta-store-compat`, `databend-meta-compat-new`, `databend-meta-compat-v1-2-873`, `databend-meta-compat-old`, `databend-meta-compat-v260629-12-0`, `databend-meta-compat-v260629-7-0`.

Declared dependencies include `anyerror`, `databend-meta-base`, `deepsize`, `derive_more`, `display-more`, `log`, `map-api`, `num_cpus`, `openraft`, `serde`, `state-machine-api`, `thiserror`, `tonic`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-test-harness"] --> N1["databend-meta-types"] --> N2["anyerror"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend-meta / databend-meta-base](14-databend-meta-base.md) · `dependencies` · `crates/server/base`

### Manifests that reference this package

- [databend-meta / databend-meta-compat-new](29-databend-meta-compat-new.md) · `dependencies` · `../../../server/types`
- [databend-meta / databend-meta-grpc-types](15-databend-meta-grpc-types.md) · `dependencies` · `crates/server/types`
- [databend-meta / databend-meta-grpc-types](15-databend-meta-grpc-types.md) · `dev-dependencies` · `crates/server/types`
- [databend-meta / databend-meta-leveled-store](16-databend-meta-leveled-store.md) · `dependencies` · `crates/server/types`
- [databend-meta / databend-meta-metrics](17-databend-meta-metrics.md) · `dependencies` · `crates/server/types`
- [databend-meta / databend-meta-raft-config](18-databend-meta-raft-config.md) · `dependencies` · `crates/server/types`
- [databend-meta / databend-meta-raft-log](19-databend-meta-raft-log.md) · `dependencies` · `crates/server/types`
- [databend-meta / databend-meta-raft-log](19-databend-meta-raft-log.md) · `dev-dependencies` · `crates/server/types`
- [databend-meta / databend-meta-raft-types](20-databend-meta-raft-types.md) · `dependencies` · `crates/server/types`
- [databend-meta / databend-meta-raft-types](20-databend-meta-raft-types.md) · `dev-dependencies` · `crates/server/types`
- [databend-meta / databend-meta-snapshot-db](23-databend-meta-snapshot-db.md) · `dependencies` · `crates/server/types`
- [databend-meta / databend-meta-snapshot-db](23-databend-meta-snapshot-db.md) · `dev-dependencies` · `crates/server/types`
- [databend-meta / databend-meta-snapshot-store](24-databend-meta-snapshot-store.md) · `dependencies` · `crates/server/types`
- [databend-meta / databend-meta-state-machine](25-databend-meta-state-machine.md) · `dependencies` · `crates/server/types`
- [databend-meta / databend-meta-storage-types](26-databend-meta-storage-types.md) · `dependencies` · `crates/server/types`
- [databend-meta / databend-meta-storage-types](26-databend-meta-storage-types.md) · `dev-dependencies` · `crates/server/types`
- [databend-meta / databend-meta-store-compat](27-databend-meta-store-compat.md) · `dependencies` · `crates/server/types`
- [databend-meta / databend-meta-store-compat](27-databend-meta-store-compat.md) · `dev-dependencies` · `crates/server/types`
- [databend-meta / databend-meta-test-harness](12-databend-meta-test-harness.md) · `dependencies` · `crates/server/types`
- [databend-meta / databend-meta](21-databend-meta.md) · `dependencies` · `crates/server/types`
- [databend-meta / databend-meta](21-databend-meta.md) · `dev-dependencies` · `crates/server/types`

## Source coverage

This directory contains 34 tracked paths outside nested package directories. The index found declarations in 32. The following files have the most matches. Counts include fields and test helpers.

- `crates/server/types/src/kv_transaction/mod.rs` · 81 matches
- `crates/server/types/src/txn_request/mod.rs` · 75 matches
- `crates/server/types/src/raft_types.rs` · 60 matches
- `crates/server/types/src/kv_transaction/operation.rs` · 47 matches

## Read the implementation

Source `databend-meta/crates/server/types/src/lib.rs:21`

```rs
mod applied_state;
mod cascade_check;
mod cluster;
mod log_entry;
```

Source `databend-meta/crates/server/types/src/lib.rs:26`

```rs
pub mod cmd;
pub mod errors;
pub mod kv_transaction;
pub mod raft_types;
```

Source `databend-meta/crates/server/types/src/lib.rs:31`

```rs
pub mod sys_data;
pub mod txn_request;

#[cfg(any(test, feature = "testing"))]
```

## Verification

Start with `crates/server/types/tests/it/cluster.rs`, `crates/server/types/tests/it/error_types.rs`, `crates/server/types/tests/it/main.rs`.

**Change impact.** Check the contract in `databend-meta-test-harness` when changing `databend-meta-types`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](29-databend-meta-compat-new.md)
