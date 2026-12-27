# tests-turmoil

Turmoil simulation tests for openraft

Source `openraft/tests-turmoil/Cargo.toml:1`. This page covers `tests-turmoil` at `a327dcadfdf6`.

## Where the code lives

`tests-turmoil/src/lib.rs`, `tests-turmoil/src/typ.rs`, `tests-turmoil/src/drift.rs`, `tests-turmoil/src/store.rs`, `tests-turmoil/src/oracle.rs`, `tests-turmoil/src/cluster.rs`.

Selected declarations and module names in source order include `cluster`, `drift`, `invariants`, `liveness`, `network`, `oracle`, `storage_model`, `store`, `typ`, `write_configs`, `NodeId`, `Node`, `Request`, `Response`, `Membership`, `Raft`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["tests-turmoil"] --> N2["Cargo.toml"] --> N3["tests-turmoil"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft-membership`, `openraft`, `openraft-rt`, `openraft-rt-tokio`.

Declared dependencies include `openraft-membership`, `openraft`, `openraft-rt`, `openraft-rt-tokio`, `clap`, `bincode`, `ctrlc`, `futures`, `rand`, `serde`, `serde_json`, `tokio`, `tracing`, `tracing-subscriber`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["tests-turmoil"] --> N1["openraft-membership"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft-membership](05-openraft-membership.md) · `dependencies` · `../membership`
- [openraft / openraft-rt-tokio](12-openraft-rt-tokio.md) · `dependencies` · `../rt-tokio`
- [openraft / openraft-rt](13-openraft-rt.md) · `dependencies` · `../rt`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../openraft`

## Source coverage

This directory contains 39 tracked paths outside nested package directories. The index found declarations in 32. The following files have the most matches. Counts include fields and test helpers.

- `tests-turmoil/src/bin/fuzz.rs` · 199 matches
- `tests-turmoil/src/store.rs` · 90 matches
- `tests-turmoil/src/invariants/tests.rs` · 75 matches
- `tests-turmoil/src/drift.rs` · 58 matches

## Read the implementation

Source `openraft/tests-turmoil/src/lib.rs:20`

```rs
pub mod cluster;
pub mod drift;
mod entry_history;
pub mod invariants;
```

Source `openraft/tests-turmoil/src/typ.rs:4`

```rs
use std::collections::BTreeSet;
use std::io::Cursor;

use serde::Deserialize;
```

Source `openraft/tests-turmoil/src/lib.rs:24`

```rs
pub mod liveness;
pub mod network;
pub mod oracle;
#[cfg(test)]
```

## Verification

Start with `tests-turmoil/src/entry_history/entry_history_test.rs`, `tests-turmoil/src/network/network_test.rs`, `tests-turmoil/src/scenarios/leader_restore_test.rs`, `tests-turmoil/src/scenarios/log_boundary_crash_test.rs`.

**Integration check.** Resolve `openraft-membership` in the environment that builds `tests-turmoil`. Record the version before comparing results across deployments.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](15-tests.md)
