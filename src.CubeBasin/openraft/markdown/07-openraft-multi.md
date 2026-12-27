# openraft-multi

Multi-Raft adapters for connection sharing across Raft groups

Source `openraft/multiraft/Cargo.toml:1`. This page covers `multiraft` at `a327dcadfdf6`.

## Where the code lives

`multiraft/src/lib.rs`, `multiraft/src/network.rs`.

Selected declarations and module names in source order include `network`, `GroupRouter`, `GroupNetworkAdapter`, `GroupNetworkFactory`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["multiraft"] --> N2["Cargo.toml"] --> N3["openraft-multi"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`.

Other manifests here that declare this name include `bench-grpc-groups`, `bench-idle-groups`, `multi-raft-kv`.

Declared dependencies include `openraft`, `anyerror`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["bench-grpc-groups"] --> N1["openraft-multi"] --> N2["openraft"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft-memstore](46-openraft-memstore.md) · `dev-dependencies` · `../stores/memstore`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../openraft`

### Manifests that reference this package

- [openraft / bench-grpc-groups](18-bench-grpc-groups.md) · `dependencies` · `../../multiraft`
- [openraft / bench-idle-groups](19-bench-idle-groups.md) · `dependencies` · `../../multiraft`
- [openraft / multi-raft-kv](27-multi-raft-kv.md) · `dependencies` · `../../multiraft`

## Source coverage

This directory contains 8 tracked paths outside nested package directories. The index found declarations in 6. The following files have the most matches. Counts include fields and test helpers.

- `multiraft/src/network.rs` · 27 matches
- `multiraft/tests/groups/local_members.rs` · 9 matches
- `multiraft/tests/groups/t50_blocked_state_machine.rs` · 6 matches
- `multiraft/tests/groups/main.rs` · 6 matches

## Read the implementation

Source `openraft/multiraft/src/lib.rs:1`

```rs
mod network;

pub use network::GroupNetworkAdapter;
pub use network::GroupNetworkFactory;
```

Source `openraft/multiraft/src/network.rs:10`

```rs
use std::future::Future;

use openraft::OptionalSend;
use openraft::OptionalSync;
```

Source `openraft/multiraft/src/network.rs:14`

```rs
use openraft::RaftTypeConfig;
use openraft::error::RPCError;
use openraft::error::ReplicationClosed;
use openraft::error::StreamingError;
```

## Verification

Start with `multiraft/tests/groups/group_network.rs`, `multiraft/tests/groups/local_members.rs`, `multiraft/tests/groups/main.rs`, `multiraft/tests/groups/t50_blocked_state_machine.rs`.

**Change impact.** Check the contract in `bench-grpc-groups` when changing `openraft-multi`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](08-openraft.md)
