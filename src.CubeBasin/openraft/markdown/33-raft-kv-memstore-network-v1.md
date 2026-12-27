# raft-kv-memstore-network-v1

An example distributed key-value store built upon `openraft`.

Source `openraft/examples/raft-kv-memstore-network-v1/Cargo.toml:1`. This page covers `examples/raft-kv-memstore-network-v1` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/raft-kv-memstore-network-v1"] --> N2["Cargo.toml"] --> N3["raft-kv-memstore-network-v1"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `app-http`, `log-mem`, `network-v1-http`, `openraft`, `sm-mem`, `types-kv`.

Declared dependencies include `app-http`, `log-mem`, `network-v1-http`, `openraft`, `sm-mem`, `types-kv`, `tokio`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["raft-kv-memstore-network-v1"] --> N1["app-http"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / app-http](21-app-http.md) · `dependencies` · `../app-http`
- [openraft / log-mem](24-log-mem.md) · `dependencies` · `../log-mem`
- [openraft / network-v1-http](28-network-v1-http.md) · `dependencies` · `../network-v1-http`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`
- [openraft / sm-mem](41-sm-mem.md) · `dependencies` · `../sm-mem`
- [openraft / types-kv](43-types-kv.md) · `dependencies` · `../types-kv`

## Source coverage

This directory contains 10 tracked paths outside nested package directories. The index found declarations in 6. The following files have the most matches. Counts include fields and test helpers.

- `examples/raft-kv-memstore-network-v1/src/lib.rs` · 11 matches
- `examples/raft-kv-memstore-network-v1/tests/cluster/test_cluster.rs` · 6 matches
- `examples/raft-kv-memstore-network-v1/src/api.rs` · 2 matches
- `examples/raft-kv-memstore-network-v1/tests/cluster/main.rs` · 1 matches

## Read the implementation

Source `openraft/examples/raft-kv-memstore-network-v1/Cargo.toml:1`

```toml
[package]
name = "raft-kv-memstore-network-v1"
version = "0.1.0"
readme = "README.md"
```

Source `openraft/examples/raft-kv-memstore-network-v1/Cargo.toml:12`

```toml
description = "An example distributed key-value store built upon `openraft`."
keywords = ["raft", "consensus"]
license = "MIT OR Apache-2.0"
repository = "https://github.com/databendlabs/openraft"
```

Source `openraft/examples/raft-kv-memstore-network-v1/Cargo.toml:23`

```toml
types-kv        = { path = "../types-kv" }

tokio              = { version = "1.35.1", features = ["full"] }
```

## Verification

Start with `examples/raft-kv-memstore-network-v1/tests/cluster/main.rs`, `examples/raft-kv-memstore-network-v1/tests/cluster/test_cluster.rs`.

**Integration check.** Resolve `app-http` in the environment that builds `raft-kv-memstore-network-v1`. Record the version before comparing results across deployments.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](34-raft-kv-memstore-opendal-snapshot-data.md)
