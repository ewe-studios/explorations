# databend-meta-state-machine

The replicated state machine over the leveled store

Source `databend-meta/crates/server/state-machine/Cargo.toml:1`. This page covers `crates/server/state-machine` at `84ad247d07af`.

## Where the code lives

`crates/server/state-machine/src/lib.rs`, `crates/server/state-machine/src/store.rs`, `crates/server/state-machine/src/utils.rs`, `crates/server/state-machine/src/kv_api.rs`, `crates/server/state-machine/src/cascade_test.rs`, `crates/server/state-machine/src/state_machine.rs`.

Selected declarations and module names in source order include `applier`, `immutable_compactor`, `state_machine`, `state_machine_api_ext`, `store`, `utils`, `RaftStateMachineStore`, `prefix_right_bound`, `seq_marked_to_seqv`, `ReadStream`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/server/state-machine"] --> N2["Cargo.toml"] --> N3["databend-meta-state-machine"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta-leveled-store`, `databend-meta-metrics`, `databend-meta-raft-config`, `databend-meta-runtime-api`, `databend-meta-snapshot-db`, `databend-meta-snapshot-store`, `databend-meta-types`.

Other manifests here that declare this name include `databend-meta`.

Declared dependencies include `async-trait`, `databend-base`, `databend-meta-leveled-store`, `databend-meta-metrics`, `databend-meta-raft-config`, `databend-meta-runtime-api`, `databend-meta-snapshot-db`, `databend-meta-snapshot-store`, `databend-meta-types`, `display-more`, `fastrace`, `futures`, `futures-util`, `log`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta"] --> N1["databend-meta-state-machine"] --> N2["async-trait"]
```

## Read the implementation

Source `databend-meta/crates/server/state-machine/src/lib.rs:28`

```rs
pub mod applier;
pub mod immutable_compactor;
mod kv_api;
pub mod state_machine;
```

Source `databend-meta/crates/server/state-machine/src/store.rs:15`

```rs
use std::collections::BTreeMap;
use std::io;
use std::marker::PhantomData;
use std::ops::Deref;
```

Source `databend-meta/crates/server/state-machine/src/lib.rs:32`

```rs
pub mod state_machine_api_ext;
pub mod store;
pub mod utils;
```

## Verification

Start with `crates/server/state-machine/src/acquire_compactor_test.rs`, `crates/server/state-machine/src/applier/applier_test.rs`, `crates/server/state-machine/src/cascade_test.rs`, `crates/server/state-machine/src/compact_with_db_test.rs`.

**Change impact.** Check the contract in `databend-meta` when changing `databend-meta-state-machine`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](26-databend-meta-storage-types.md)
