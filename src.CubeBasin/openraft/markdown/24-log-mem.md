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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft-membership](05-openraft-membership.md) · `dev-dependencies` · `../../membership`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`
- [openraft / openraft](08-openraft.md) · `dev-dependencies` · `../../openraft`
- [openraft / sm-mem](41-sm-mem.md) · `dev-dependencies` · `../sm-mem`
- [openraft / types-kv](43-types-kv.md) · `dev-dependencies` · `../types-kv`

### Manifests that reference this package

- [openraft / bench-durable](17-bench-durable.md) · `dev-dependencies` · `../../examples/log-mem`
- [openraft / multi-raft-kv](27-multi-raft-kv.md) · `dependencies` · `../log-mem`
- [openraft / network-v2-http](29-network-v2-http.md) · `dev-dependencies` · `../log-mem`
- [openraft / openraft-legacy](03-openraft-legacy.md) · `dev-dependencies` · `../examples/log-mem`
- [openraft / raft-kv-memstore-dedup](31-raft-kv-memstore-dedup.md) · `dependencies` · `../log-mem`
- [openraft / raft-kv-memstore-grpc](32-raft-kv-memstore-grpc.md) · `dependencies` · `../log-mem`
- [openraft / raft-kv-memstore-network-v1](33-raft-kv-memstore-network-v1.md) · `dependencies` · `../log-mem`
- [openraft / raft-kv-memstore-opendal-snapshot-data](34-raft-kv-memstore-opendal-snapshot-data.md) · `dependencies` · `../log-mem`
- [openraft / raft-kv-memstore-weighted-membership](36-raft-kv-memstore-weighted-membership.md) · `dependencies` · `../log-mem`
- [openraft / raft-kv-memstore](37-raft-kv-memstore.md) · `dependencies` · `../log-mem`
- [openraft / sm-rocks](42-sm-rocks.md) · `dev-dependencies` · `../log-mem`

## Source coverage

This directory contains 6 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `examples/log-mem/src/log_store.rs` · 19 matches
- `examples/log-mem/tests/suite_threshold_membership.rs` · 3 matches
- `examples/log-mem/src/lib.rs` · 1 matches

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
