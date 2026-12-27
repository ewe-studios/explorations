# raft-kv-memstore-opendal-snapshot-data

An example distributed key-value store built upon `openraft`.

Source `openraft/examples/raft-kv-memstore-opendal-snapshot-data/Cargo.toml:1`. This page covers `examples/raft-kv-memstore-opendal-snapshot-data` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/raft-kv-memstore-opendal-snapshot-data"] --> N2["Cargo.toml"] --> N3["raft-kv-memstore-opendal-snapshot-data"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `log-mem`, `openraft`, `types-kv`.

Declared dependencies include `log-mem`, `openraft`, `types-kv`, `bytes`, `futures`, `opendal`, `serde`, `serde_json`, `tracing`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["raft-kv-memstore-opendal-snapshot-data"] --> N1["log-mem"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / log-mem](24-log-mem.md) · `dependencies` · `../log-mem`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`
- [openraft / types-kv](43-types-kv.md) · `dependencies` · `../types-kv`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 8. The following files have the most matches. Counts include fields and test helpers.

- `examples/raft-kv-memstore-opendal-snapshot-data/src/store.rs` · 25 matches
- `examples/raft-kv-memstore-opendal-snapshot-data/src/lib.rs` · 16 matches
- `examples/raft-kv-memstore-opendal-snapshot-data/src/app.rs` · 13 matches
- `examples/raft-kv-memstore-opendal-snapshot-data/src/network.rs` · 11 matches

## Read the implementation

Source `openraft/examples/raft-kv-memstore-opendal-snapshot-data/Cargo.toml:1`

```toml
[package]
name = "raft-kv-memstore-opendal-snapshot-data"
version = "0.1.0"
readme = "README.md"
```

Source `openraft/examples/raft-kv-memstore-opendal-snapshot-data/Cargo.toml:13`

```toml
description = "An example distributed key-value store built upon `openraft`."
keywords = ["raft", "consensus"]
license = "MIT OR Apache-2.0"
repository = "https://github.com/databendlabs/openraft"
```

Source `openraft/examples/raft-kv-memstore-opendal-snapshot-data/Cargo.toml:25`

```toml
opendal    = { version = "0.48.0" }
serde      = { version = "1.0.114", features = ["derive"] }
serde_json = { version = "1.0.57" }
tracing    = { version = "0.1.29" }
```

## Verification

Start with `examples/raft-kv-memstore-opendal-snapshot-data/tests/cluster/main.rs`, `examples/raft-kv-memstore-opendal-snapshot-data/tests/cluster/test_cluster.rs`.

**Integration check.** Resolve `log-mem` in the environment that builds `raft-kv-memstore-opendal-snapshot-data`. Record the version before comparing results across deployments.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](35-raft-kv-memstore-single-threaded.md)
