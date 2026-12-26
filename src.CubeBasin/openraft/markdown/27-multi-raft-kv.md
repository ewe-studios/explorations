# multi-raft-kv

An example Multi-Raft distributed key-value store with 3 groups built upon `openraft`.

Source `openraft/examples/multi-raft-kv/Cargo.toml:1`. This page covers `examples/multi-raft-kv` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/multi-raft-kv"] --> N2["Cargo.toml"] --> N3["multi-raft-kv"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `log-mem`, `openraft`, `openraft-multi`, `sm-mem`, `types-kv`.

Declared dependencies include `log-mem`, `openraft`, `openraft-multi`, `sm-mem`, `types-kv`, `futures`, `serde`, `serde_json`, `tracing`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["multi-raft-kv"] --> N1["log-mem"]
```

## Read the implementation

Source `openraft/examples/multi-raft-kv/Cargo.toml:1`

```toml
[package]
name = "multi-raft-kv"
version = "0.1.0"
readme = "README.md"
```

Source `openraft/examples/multi-raft-kv/Cargo.toml:12`

```toml
keywords = ["raft", "consensus", "multi-raft"]
license = "MIT OR Apache-2.0"
repository = "https://github.com/databendlabs/openraft"
```

Source `openraft/examples/multi-raft-kv/Cargo.toml:23`

```toml
futures    = { version = "0.3" }
serde      = { version = "1", features = ["derive"] }
serde_json = { version = "1" }
tracing    = { version = "0.1" }
```

## Verification

Start with `examples/multi-raft-kv/tests/cluster/main.rs`, `examples/multi-raft-kv/tests/cluster/test_cluster.rs`, `examples/multi-raft-kv/tests/cluster/test_transfer_leader.rs`, `examples/multi-raft-kv/tests/cluster/test_type_mismatch.rs`.

**Integration check.** Resolve `log-mem` in the environment that builds `multi-raft-kv`. Record the version before comparing results across deployments.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](28-network-v1-http.md)
