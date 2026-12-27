# raft-kv-rkyv

Archive-backed Raft entries using application-managed rkyv buffers

Source `openraft/examples/raft-kv-rkyv/Cargo.toml:1`. This page covers `examples/raft-kv-rkyv` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/raft-kv-rkyv"] --> N2["Cargo.toml"] --> N3["raft-kv-rkyv"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`.

Declared dependencies include `anyhow`, `bincode`, `crc32fast`, `fs4`, `futures`, `openraft`, `rkyv`, `serde`, `tokio`, `tracing`, `tracing-subscriber`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["raft-kv-rkyv"] --> N1["anyhow"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`
- [openraft / openraft](08-openraft.md) · `dev-dependencies` · `../../openraft`

## Source coverage

This directory contains 18 tracked paths outside nested package directories. The index found declarations in 16. The following files have the most matches. Counts include fields and test helpers.

- `examples/raft-kv-rkyv/src/main.rs` · 23 matches
- `examples/raft-kv-rkyv/src/log_store.rs` · 19 matches
- `examples/raft-kv-rkyv/src/cluster.rs` · 18 matches
- `examples/raft-kv-rkyv/src/state_machine.rs` · 14 matches

## Read the implementation

Source `openraft/examples/raft-kv-rkyv/Cargo.toml:1`

```toml
[package]
name = "raft-kv-rkyv"
version = "0.1.0"
edition = "2024"
```

Source `openraft/examples/raft-kv-rkyv/Cargo.toml:9`

```toml
[dependencies]
anyhow = "1"
bincode = "1.3"
crc32fast = "1"
```

Source `openraft/examples/raft-kv-rkyv/Cargo.toml:17`

```toml
serde = { version = "1", features = ["derive"] }
tokio = { version = "1.39", features = ["macros", "rt-multi-thread", "sync", "time"] }
tracing = "0.1"
tracing-subscriber = { version = "0.3", features = ["env-filter"] }
```

## Verification

Start with `examples/raft-kv-rkyv/src/connection/connection_test.rs`, `examples/raft-kv-rkyv/src/log_store/log_store_test.rs`, `examples/raft-kv-rkyv/src/main/main_test.rs`.

**Integration check.** Resolve `anyhow` in the environment that builds `raft-kv-rkyv`. Record the version before comparing results across deployments.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](39-raft-kv-rocksdb.md)
