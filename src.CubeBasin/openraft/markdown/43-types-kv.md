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
