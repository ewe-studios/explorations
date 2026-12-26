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
