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
