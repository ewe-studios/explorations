# openraft-legacy

Legacy compatibility layer for deprecated Openraft APIs

Source `openraft/legacy/Cargo.toml:1`. This page covers `legacy` at `a327dcadfdf6`.

## Where the code lives

`legacy/src/lib.rs`, `legacy/src/testing.rs`, `legacy/src/network_v1/mod.rs`, `legacy/src/network_v1/sender.rs`, `legacy/src/network_v1/adapter.rs`, `legacy/src/network_v1/raft_network.rs`.

Selected declarations and module names in source order include `network_v1`, `prelude`, `adapter`, `errors`, `message`, `raft_network`, `receiver`, `snapshot_receiver_factory`, `Sender`, `Adapter`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["legacy"] --> N2["Cargo.toml"] --> N3["openraft-legacy"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`, `openraft-macros`.

Other manifests here that declare this name include `network-v1-http`, `sm-mem`, `openraft-memstore`, `tests`.

Declared dependencies include `openraft`, `openraft-macros`, `anyerror`, `derive_more`, `display-more`, `futures`, `serde`, `thiserror`, `tokio`, `tracing`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["network-v1-http"] --> N1["openraft-legacy"] --> N2["openraft"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / log-mem](24-log-mem.md) · `dev-dependencies` · `../examples/log-mem`
- [openraft / openraft-macros](04-openraft-macros.md) · `dependencies` · `../macros`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../openraft`
- [openraft / openraft](08-openraft.md) · `dev-dependencies` · `../openraft`

### Manifests that reference this package

- [openraft / network-v1-http](28-network-v1-http.md) · `dependencies` · `../../legacy`
- [openraft / openraft-memstore](46-openraft-memstore.md) · `dependencies` · `../../legacy`
- [openraft / sm-mem](41-sm-mem.md) · `dependencies` · `../../legacy`
- [openraft / tests](15-tests.md) · `dependencies` · `../legacy`

## Source coverage

This directory contains 25 tracked paths outside nested package directories. The index found declarations in 22. The following files have the most matches. Counts include fields and test helpers.

- `legacy/src/network_v1/receiver/chunked_snapshot_receiver/file_receiver_test.rs` · 39 matches
- `legacy/src/network_v1/sender/sender_test.rs` · 25 matches
- `legacy/src/network_v1/receiver/streaming/streaming_test.rs` · 17 matches
- `legacy/src/network_v1/message/append_entries_response.rs` · 13 matches

## Read the implementation

Source `openraft/legacy/src/lib.rs:101`

```rs
pub mod network_v1;

#[cfg(test)]
mod testing;
```

Source `openraft/legacy/src/network_v1/mod.rs:49`

```rs
mod adapter;
mod errors;
mod message;
mod raft_network;
```

Source `openraft/legacy/src/network_v1/sender.rs:3`

```rs
use std::cmp::Ordering;
use std::future::Future;
use std::io;
use std::io::SeekFrom;
```

## Verification

Start with `legacy/src/network_v1/receiver/chunked_snapshot_receiver/file_receiver_test.rs`, `legacy/src/network_v1/receiver/streaming/streaming_test.rs`, `legacy/src/network_v1/sender/sender_test.rs`.

**Change impact.** Check the contract in `network-v1-http` when changing `openraft-legacy`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](04-openraft-macros.md)
