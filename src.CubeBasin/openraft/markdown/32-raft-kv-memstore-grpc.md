# raft-kv-memstore-grpc

An example distributed key-value store built upon `openraft`.

Source `openraft/examples/raft-kv-memstore-grpc/Cargo.toml:1`. This page covers `examples/raft-kv-memstore-grpc` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/raft-kv-memstore-grpc"] --> N2["Cargo.toml"] --> N3["raft-kv-memstore-grpc"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `log-mem`, `openraft`.

Other manifests here that declare this name include `bench-grpc-groups`.

Declared dependencies include `log-mem`, `openraft`, `clap`, `futures`, `prost`, `tonic`, `tonic-prost`, `tracing`, `tracing-subscriber`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["bench-grpc-groups"] --> N1["raft-kv-memstore-grpc"] --> N2["log-mem"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / log-mem](24-log-mem.md) · `dependencies` · `../log-mem`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`

### Manifests that reference this package

- [openraft / bench-grpc-groups](18-bench-grpc-groups.md) · `dependencies` · `../../examples/raft-kv-memstore-grpc`

## Source coverage

This directory contains 36 tracked paths outside nested package directories. The index found declarations in 33. The following files have the most matches. Counts include fields and test helpers.

- `examples/raft-kv-memstore-grpc/src/network/mod.rs` · 24 matches
- `examples/raft-kv-memstore-grpc/src/store/mod.rs` · 19 matches
- `examples/raft-kv-memstore-grpc/tests/test_cluster.rs` · 18 matches
- `examples/raft-kv-memstore-grpc/src/network/full_snapshot_test.rs` · 17 matches

## Read the implementation

Source `openraft/examples/raft-kv-memstore-grpc/Cargo.toml:1`

```toml
[package]
name = "raft-kv-memstore-grpc"
version = "0.1.0"
readme = "README.md"
```

Source `openraft/examples/raft-kv-memstore-grpc/Cargo.toml:15`

```toml

[[bin]]
name = "raft-key-value"
path = "src/bin/main.rs"
```

Source `openraft/examples/raft-kv-memstore-grpc/Cargo.toml:30`

```toml
tracing-subscriber = { version = "0.3.23", features = ["env-filter"] }

[dev-dependencies]
anyhow = { version = "1.0.63" }
```

## Verification

Start with `examples/raft-kv-memstore-grpc/src/grpc/raft_service/raft_service_test.rs`, `examples/raft-kv-memstore-grpc/src/network/full_snapshot_test.rs`, `examples/raft-kv-memstore-grpc/src/store/snapshot_test.rs`, `examples/raft-kv-memstore-grpc/tests/snapshot_to_learner.rs`.

**Change impact.** Check the contract in `bench-grpc-groups` when changing `raft-kv-memstore-grpc`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](33-raft-kv-memstore-network-v1.md)
