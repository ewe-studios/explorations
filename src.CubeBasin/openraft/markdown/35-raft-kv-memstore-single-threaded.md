# raft-kv-memstore-single-threaded

An example distributed key-value store built upon `openraft`.

Source `openraft/examples/raft-kv-memstore-single-threaded/Cargo.toml:1`. This page covers `examples/raft-kv-memstore-single-threaded` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/raft-kv-memstore-single-threaded"] --> N2["Cargo.toml"] --> N3["raft-kv-memstore-single-threaded"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`.

Declared dependencies include `openraft`, `futures`, `serde`, `serde_json`, `tracing`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["raft-kv-memstore-single-threaded"] --> N1["openraft"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 8. The following files have the most matches. Counts include fields and test helpers.

- `examples/raft-kv-memstore-single-threaded/src/store.rs` · 42 matches
- `examples/raft-kv-memstore-single-threaded/src/lib.rs` · 19 matches
- `examples/raft-kv-memstore-single-threaded/src/app.rs` · 13 matches
- `examples/raft-kv-memstore-single-threaded/src/network.rs` · 10 matches

## Read the implementation

Source `openraft/examples/raft-kv-memstore-single-threaded/Cargo.toml:1`

```toml
[package]
name = "raft-kv-memstore-single-threaded"
version = "0.1.0"
readme = "README.md"
```

Source `openraft/examples/raft-kv-memstore-single-threaded/Cargo.toml:11`

```toml
categories = ["algorithms", "asynchronous", "data-structures"]
description = "An example distributed key-value store built upon `openraft`."
keywords = ["raft", "consensus"]
license = "MIT OR Apache-2.0"
```

Source `openraft/examples/raft-kv-memstore-single-threaded/Cargo.toml:22`

```toml
serde_json = { version = "1.0.57" }
tracing    = { version = "0.1.29" }

[dev-dependencies]
```

## Verification

Start with `examples/raft-kv-memstore-single-threaded/tests/cluster/main.rs`, `examples/raft-kv-memstore-single-threaded/tests/cluster/test_cluster.rs`.

**Integration check.** Resolve `openraft` in the environment that builds `raft-kv-memstore-single-threaded`. Record the version before comparing results across deployments.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](36-raft-kv-memstore-weighted-membership.md)
