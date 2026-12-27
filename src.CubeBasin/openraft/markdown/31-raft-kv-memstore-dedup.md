# raft-kv-memstore-dedup

The raft-kv-memstore example with writes that carry request IDs, built upon `openraft`.

Source `openraft/examples/raft-kv-memstore-dedup/Cargo.toml:1`. This page covers `examples/raft-kv-memstore-dedup` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/raft-kv-memstore-dedup"] --> N2["Cargo.toml"] --> N3["raft-kv-memstore-dedup"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `app-http`, `log-mem`, `network-v2-http`, `openraft`, `sm-mem`, `types-kv`.

Declared dependencies include `app-http`, `log-mem`, `network-v2-http`, `openraft`, `sm-mem`, `types-kv`, `clap`, `tokio`, `tracing-subscriber`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["raft-kv-memstore-dedup"] --> N1["app-http"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / app-http](21-app-http.md) · `dependencies` · `../app-http`
- [openraft / log-mem](24-log-mem.md) · `dependencies` · `../log-mem`
- [openraft / network-v2-http](29-network-v2-http.md) · `dependencies` · `../network-v2-http`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`
- [openraft / sm-mem](41-sm-mem.md) · `dependencies` · `../sm-mem`
- [openraft / types-kv](43-types-kv.md) · `dependencies` · `../types-kv`

## Source coverage

This directory contains 9 tracked paths outside nested package directories. The index found declarations in 5. The following files have the most matches. Counts include fields and test helpers.

- `examples/raft-kv-memstore-dedup/src/lib.rs` · 12 matches
- `examples/raft-kv-memstore-dedup/src/retry_test.rs` · 10 matches
- `examples/raft-kv-memstore-dedup/src/bin/main.rs` · 5 matches
- `examples/raft-kv-memstore-dedup/src/http_api.rs` · 1 matches

## Read the implementation

Source `openraft/examples/raft-kv-memstore-dedup/Cargo.toml:1`

```toml
[package]
name = "raft-kv-memstore-dedup"
version = "0.1.0"
readme = "README.md"
```

Source `openraft/examples/raft-kv-memstore-dedup/Cargo.toml:13`

```toml
license = "MIT OR Apache-2.0"
repository = "https://github.com/databendlabs/openraft"

[[bin]]
```

Source `openraft/examples/raft-kv-memstore-dedup/Cargo.toml:26`

```toml
types-kv        = { path = "../types-kv" }

clap               = { version = "4.1.11", features = ["derive", "env"] }
tokio              = { version = "1.35.1", features = ["full"] }
```

## Verification

Start with `examples/raft-kv-memstore-dedup/src/retry_test.rs`.

**Integration check.** Resolve `app-http` in the environment that builds `raft-kv-memstore-dedup`. Record the version before comparing results across deployments.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](32-raft-kv-memstore-grpc.md)
