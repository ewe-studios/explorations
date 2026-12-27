# openraft-memstore

A in-memory implementation of the `openraft::RaftLogStorage` and `openraft::RaftStateMachine` trait.

Source `openraft/stores/memstore/Cargo.toml:1`. This page covers `stores/memstore` at `a327dcadfdf6`.

## Where the code lives

`stores/memstore/src/lib.rs`, `stores/memstore/src/test.rs`, `stores/memstore/src/operation_gate.rs`.

Selected declarations and module names in source order include `operation_gate`, `ClientRequest`, `IntoMemClientRequest`, `ClientResponse`, `MemNodeId`, `MemStoreSnapshot`, `MemStoreStateMachine`, `BlockOperation`, `BlockConfig`, `MemLogStore`, `MemStateMachine`, `new_mem_store`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["stores/memstore"] --> N2["Cargo.toml"] --> N3["openraft-memstore"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`, `openraft-legacy`, `openraft-rt-sim`, `openraft-rt-tokio`.

Other manifests here that declare this name include `bench-idle-groups`, `tests`.

Declared dependencies include `openraft`, `openraft-legacy`, `openraft-rt-sim`, `openraft-rt-tokio`, `derive_more`, `futures`, `serde`, `serde_json`, `tokio`, `tracing`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["bench-idle-groups"] --> N1["openraft-memstore"] --> N2["openraft"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft-legacy](03-openraft-legacy.md) · `dependencies` · `../../legacy`
- [openraft / openraft-rt-sim](11-openraft-rt-sim.md) · `dependencies` · `../../rt-sim`
- [openraft / openraft-rt-tokio](12-openraft-rt-tokio.md) · `dependencies` · `../../rt-tokio`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`
- [openraft / openraft](08-openraft.md) · `dev-dependencies` · `../../openraft`

### Manifests that reference this package

- [openraft / bench-idle-groups](19-bench-idle-groups.md) · `dependencies` · `../../stores/memstore`
- [openraft / log-fjall](23-log-fjall.md) · `dev-dependencies` · `../../stores/memstore`
- [openraft / log-rocks](25-log-rocks.md) · `dev-dependencies` · `../../stores/memstore`
- [openraft / log-wal](26-log-wal.md) · `dev-dependencies` · `../../stores/memstore`
- [openraft / openraft-multi](07-openraft-multi.md) · `dev-dependencies` · `../stores/memstore`
- [openraft / tests](15-tests.md) · `dependencies` · `../stores/memstore`

## Source coverage

This directory contains 5 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `stores/memstore/src/lib.rs` · 92 matches
- `stores/memstore/src/operation_gate.rs` · 8 matches
- `stores/memstore/src/test.rs` · 7 matches

## Read the implementation

Source `openraft/stores/memstore/src/lib.rs:4`

```rs
mod operation_gate;
#[cfg(test)]
mod test;
```

Source `openraft/stores/memstore/src/lib.rs:8`

```rs
use std::collections::BTreeMap;
use std::collections::HashMap;
use std::fmt::Debug;
use std::io;
```

Source `openraft/stores/memstore/src/lib.rs:12`

```rs
use std::io::Cursor;
use std::ops::RangeBounds;
use std::sync::Arc;
use std::sync::Mutex;
```

## Verification

**Change impact.** Check the contract in `bench-idle-groups` when changing `openraft-memstore`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](47-openraft-golden-gen.md)
