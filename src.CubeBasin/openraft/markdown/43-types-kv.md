# types-kv

Defines types for a key-value example.

Source `openraft/examples/types-kv/Cargo.toml:1`. This page covers `examples/types-kv` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/types-kv"] --> N2["Cargo.toml"] --> N3["types-kv"]
```

## Dependency boundary

Other manifests here that declare this name include `bench-durable`, `multi-raft-kv`, `raft-kv-log-wal-sm-mem`, `raft-kv-memstore-dedup`, `raft-kv-memstore-network-v1`, `raft-kv-memstore-opendal-snapshot-data`, `raft-kv-memstore-weighted-membership`, `raft-kv-memstore`, `raft-kv-rocksdb`, `sm-fjall`, `sm-mem`, `sm-rocks`, `openraft-jepsen-app`.

Declared dependencies include `serde`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["bench-durable"] --> N1["types-kv"] --> N2["serde"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Manifests that reference this package

- [openraft / bench-durable](17-bench-durable.md) · `dependencies` · `../../examples/types-kv`
- [openraft / log-mem](24-log-mem.md) · `dev-dependencies` · `../types-kv`
- [openraft / multi-raft-kv](27-multi-raft-kv.md) · `dependencies` · `../types-kv`
- [openraft / network-v2-http](29-network-v2-http.md) · `dev-dependencies` · `../types-kv`
- [openraft / openraft-jepsen-app](44-openraft-jepsen-app.md) · `dependencies` · `../../examples/types-kv`
- [openraft / raft-kv-log-wal-sm-mem](30-raft-kv-log-wal-sm-mem.md) · `dependencies` · `../types-kv`
- [openraft / raft-kv-memstore-dedup](31-raft-kv-memstore-dedup.md) · `dependencies` · `../types-kv`
- [openraft / raft-kv-memstore-network-v1](33-raft-kv-memstore-network-v1.md) · `dependencies` · `../types-kv`
- [openraft / raft-kv-memstore-opendal-snapshot-data](34-raft-kv-memstore-opendal-snapshot-data.md) · `dependencies` · `../types-kv`
- [openraft / raft-kv-memstore-weighted-membership](36-raft-kv-memstore-weighted-membership.md) · `dependencies` · `../types-kv`
- [openraft / raft-kv-memstore](37-raft-kv-memstore.md) · `dependencies` · `../types-kv`
- [openraft / raft-kv-rocksdb](39-raft-kv-rocksdb.md) · `dependencies` · `../types-kv`
- [openraft / sm-fjall](40-sm-fjall.md) · `dependencies` · `../types-kv`
- [openraft / sm-mem](41-sm-mem.md) · `dependencies` · `../types-kv`
- [openraft / sm-rocks](42-sm-rocks.md) · `dependencies` · `../types-kv`

## Source coverage

This directory contains 6 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `examples/types-kv/src/lib.rs` · 17 matches
- `examples/types-kv/src/kv_command.rs` · 7 matches
- `examples/types-kv/src/dedup_request.rs` · 6 matches
- `examples/types-kv/src/request_id.rs` · 5 matches

## Read the implementation

Source `openraft/examples/types-kv/Cargo.toml:1`

```toml
[package]
name = "types-kv"
version = "0.1.0"
```

Source `openraft/examples/types-kv/Cargo.toml:4`

```toml
edition = "2021"

[dependencies]
```

Source `openraft/examples/types-kv/Cargo.toml:8`

```toml

[dev-dependencies]
postcard = { version = "1", features = ["alloc"] }
```

## Verification

**Change impact.** Check the contract in `bench-durable` when changing `types-kv`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](44-openraft-jepsen-app.md)
