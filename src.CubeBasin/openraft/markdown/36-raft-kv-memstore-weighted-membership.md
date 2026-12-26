# raft-kv-memstore-weighted-membership

The raft-kv-memstore example with a weighted membership, built upon `openraft`.

Source `openraft/examples/raft-kv-memstore-weighted-membership/Cargo.toml:1`. This page covers `examples/raft-kv-memstore-weighted-membership` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/raft-kv-memstore-weighted-membership"] --> N2["Cargo.toml"] --> N3["raft-kv-memstore-weighted-membership"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `app-http`, `log-mem`, `network-v2-http`, `openraft`, `openraft-membership`, `sm-mem`, `types-kv`.

Declared dependencies include `app-http`, `log-mem`, `network-v2-http`, `openraft`, `openraft-membership`, `sm-mem`, `types-kv`, `clap`, `serde`, `tokio`, `tracing-subscriber`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["raft-kv-memstore-weighted-membership"] --> N1["app-http"]
```

## Read the implementation

Source `openraft/examples/raft-kv-memstore-weighted-membership/Cargo.toml:1`

```toml
[package]
name = "raft-kv-memstore-weighted-membership"
version = "0.1.0"
readme = "README.md"
```

Source `openraft/examples/raft-kv-memstore-weighted-membership/Cargo.toml:15`

```toml

[[bin]]
name = "raft-key-value-weighted"
path = "src/bin/main.rs"
```

Source `openraft/examples/raft-kv-memstore-weighted-membership/Cargo.toml:29`

```toml
clap               = { version = "4.1.11", features = ["derive", "env"] }
serde              = { version = "1.0.114", features = ["derive"] }
tokio              = { version = "1.35.1", features = ["full"] }
tracing-subscriber = { version = "0.3.0", features = ["env-filter"] }
```

## Verification

Start with `examples/raft-kv-memstore-weighted-membership/src/membership_api/membership_api_test.rs`, `examples/raft-kv-memstore-weighted-membership/tests/cluster/main.rs`, `examples/raft-kv-memstore-weighted-membership/tests/cluster/nodes.rs`, `examples/raft-kv-memstore-weighted-membership/tests/cluster/test_weighted_membership.rs`.

**Integration check.** Resolve `app-http` in the environment that builds `raft-kv-memstore-weighted-membership`. Record the version before comparing results across deployments.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](37-raft-kv-memstore.md)
