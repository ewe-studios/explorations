# openraft-membership

Provided membership implementations for OpenRaft

Source `openraft/membership/Cargo.toml:1`. This page covers `membership` at `a327dcadfdf6`.

## Where the code lives

`membership/src/lib.rs`, `membership/src/config.rs`, `membership/src/testing.rs`, `membership/src/node_change.rs`, `membership/src/serde_prop_test.rs`, `membership/src/transition_prop_test.rs`.

Selected declarations and module names in source order include `errors`, `quorum`, `config`, `explicit`, `grid`, `hierarchical`, `node_change`, `threshold`, `weighted`, `docs`, `Config`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["membership"] --> N2["Cargo.toml"] --> N3["openraft-membership"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`, `openraft-macros`.

Other manifests here that declare this name include `raft-kv-memstore-weighted-membership`, `tests-turmoil`.

Declared dependencies include `openraft`, `openraft-macros`, `display-more`, `quorum-set`, `serde`, `thiserror`, `tracing`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["raft-kv-memstore-weighted-membership"] --> N1["openraft-membership"] --> N2["openraft"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft-macros](04-openraft-macros.md) · `dependencies` · `../macros`
- [openraft / openraft-rt-tokio](12-openraft-rt-tokio.md) · `dev-dependencies` · `../rt-tokio`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../openraft`

### Manifests that reference this package

- [openraft / log-mem](24-log-mem.md) · `dev-dependencies` · `../../membership`
- [openraft / raft-kv-memstore-weighted-membership](36-raft-kv-memstore-weighted-membership.md) · `dependencies` · `../../membership`
- [openraft / tests-turmoil](14-tests-turmoil.md) · `dependencies` · `../membership`
- [openraft / tests](15-tests.md) · `dev-dependencies` · `../membership`

## Source coverage

This directory contains 65 tracked paths outside nested package directories. The index found declarations in 57. The following files have the most matches. Counts include fields and test helpers.

- `membership/src/hierarchical/hierarchical_membership_test.rs` · 33 matches
- `membership/src/transition_prop_test.rs` · 31 matches
- `membership/src/threshold/threshold_membership_test.rs` · 29 matches
- `membership/src/serde_prop_test.rs` · 28 matches

## Read the implementation

Source `openraft/membership/src/lib.rs:26`

```rs
mod config;
pub mod errors;
mod explicit;
mod grid;
```

Source `openraft/membership/src/config.rs:1`

```rs
use std::collections::BTreeMap;
use std::collections::BTreeSet;

use openraft::Node;
```

Source `openraft/membership/src/lib.rs:30`

```rs
mod hierarchical;
mod node_change;
pub mod quorum;
#[cfg(all(test, feature = "serde"))]
```

## Verification

Start with `membership/src/config/config_serde_test.rs`, `membership/src/config/config_test.rs`, `membership/src/explicit/explicit_change/explicit_change_test.rs`, `membership/src/explicit/explicit_membership_test.rs`.

**Change impact.** Check the contract in `raft-kv-memstore-weighted-membership` when changing `openraft-membership`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](06-openraft-metrics-otel.md)
