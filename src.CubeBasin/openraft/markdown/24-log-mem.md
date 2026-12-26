# log-mem

An example in-memory log storage for `openraft`.

Source `openraft/examples/log-mem/Cargo.toml:1`. This page covers `examples/log-mem` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/log-mem"] --> N2["Cargo.toml"] --> N3["log-mem"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`.

Other manifests here that declare this name include `multi-raft-kv`, `raft-kv-memstore-dedup`, `raft-kv-memstore-grpc`, `raft-kv-memstore-network-v1`, `raft-kv-memstore-opendal-snapshot-data`, `raft-kv-memstore-weighted-membership`, `raft-kv-memstore`.

Declared dependencies include `futures`, `openraft`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["multi-raft-kv"] --> N1["log-mem"] --> N2["futures"]
```

## Read the implementation

Source `openraft/examples/log-mem/Cargo.toml:1`

```toml
[package]
name = "log-mem"
version = "0.1.0"
readme = "README.md"
```

Source `openraft/examples/log-mem/Cargo.toml:11`

```toml
description = "An example in-memory log storage for `openraft`."
keywords = ["raft", "consensus"]
license = "MIT OR Apache-2.0"
repository = "https://github.com/databendlabs/openraft"
```

Source `openraft/examples/log-mem/Cargo.toml:21`

```toml
openraft = { path = "../../openraft", default-features = false, features = ["proptest"] }
openraft-membership = { path = "../../membership", version = "0.10.2" }
sm-mem = { path = "../sm-mem" }
types-kv = { path = "../types-kv" }
```

## Verification

Start with `examples/log-mem/tests/suite_threshold_membership.rs`.

**Change impact.** Check the contract in `multi-raft-kv` when changing `log-mem`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](25-log-rocks.md)
