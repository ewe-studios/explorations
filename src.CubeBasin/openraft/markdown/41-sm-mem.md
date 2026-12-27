# sm-mem

An example in-memory state machine for `openraft`.

Source `openraft/examples/sm-mem/Cargo.toml:1`. This page covers `examples/sm-mem` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/sm-mem"] --> N2["Cargo.toml"] --> N3["sm-mem"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`, `openraft-legacy`, `types-kv`.

Other manifests here that declare this name include `multi-raft-kv`, `raft-kv-log-wal-sm-mem`, `raft-kv-memstore-dedup`, `raft-kv-memstore-network-v1`, `raft-kv-memstore-weighted-membership`, `raft-kv-memstore`.

Declared dependencies include `futures`, `openraft`, `openraft-legacy`, `serde`, `serde_json`, `tracing`, `types-kv`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["multi-raft-kv"] --> N1["sm-mem"] --> N2["futures"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft-legacy](03-openraft-legacy.md) · `dependencies` · `../../legacy`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`
- [openraft / types-kv](43-types-kv.md) · `dependencies` · `../types-kv`

### Manifests that reference this package

- [openraft / log-mem](24-log-mem.md) · `dev-dependencies` · `../sm-mem`
- [openraft / multi-raft-kv](27-multi-raft-kv.md) · `dependencies` · `../sm-mem`
- [openraft / network-v2-http](29-network-v2-http.md) · `dev-dependencies` · `../sm-mem`
- [openraft / raft-kv-log-wal-sm-mem](30-raft-kv-log-wal-sm-mem.md) · `dependencies` · `../sm-mem`
- [openraft / raft-kv-memstore-dedup](31-raft-kv-memstore-dedup.md) · `dependencies` · `../sm-mem`
- [openraft / raft-kv-memstore-network-v1](33-raft-kv-memstore-network-v1.md) · `dependencies` · `../sm-mem`
- [openraft / raft-kv-memstore-weighted-membership](36-raft-kv-memstore-weighted-membership.md) · `dependencies` · `../sm-mem`
- [openraft / raft-kv-memstore](37-raft-kv-memstore.md) · `dependencies` · `../sm-mem`

## Source coverage

This directory contains 4 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `examples/sm-mem/src/lib.rs` · 31 matches
- `examples/sm-mem/src/client_session.rs` · 3 matches

## Read the implementation

Source `openraft/examples/sm-mem/Cargo.toml:1`

```toml
[package]
name = "sm-mem"
version = "0.1.0"
readme = "README.md"
```

Source `openraft/examples/sm-mem/Cargo.toml:9`

```toml
]
categories = ["algorithms", "asynchronous", "data-structures"]
description = "An example in-memory state machine for `openraft`."
keywords = ["raft", "consensus"]
```

Source `openraft/examples/sm-mem/Cargo.toml:18`

```toml
openraft = { path = "../../openraft", default-features = false, features = ["type-alias", "tokio-rt"] }
openraft-legacy = { path = "../../legacy" }
serde = { version = "1.0", features = ["derive"] }
serde_json = "1.0"
```

## Verification

**Change impact.** Check the contract in `multi-raft-kv` when changing `sm-mem`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](42-sm-rocks.md)
