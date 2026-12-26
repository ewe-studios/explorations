# network-v2-http

An example network implementation v2 built upon `openraft`.

Source `openraft/examples/network-v2-http/Cargo.toml:1`. This page covers `examples/network-v2-http` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/network-v2-http"] --> N2["Cargo.toml"] --> N3["network-v2-http"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`.

Other manifests here that declare this name include `raft-kv-log-wal-sm-mem`, `raft-kv-memstore-dedup`, `raft-kv-memstore-weighted-membership`, `raft-kv-memstore`, `raft-kv-rocksdb`, `openraft-jepsen-app`.

Declared dependencies include `openraft`, `bytes`, `http-body-util`, `hyper`, `hyper-util`, `log`, `reqwest`, `serde`, `serde_json`, `tokio`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["raft-kv-log-wal-sm-mem"] --> N1["network-v2-http"] --> N2["openraft"]
```

## Read the implementation

Source `openraft/examples/network-v2-http/Cargo.toml:1`

```toml
[package]
name = "network-v2-http"
version = "0.1.0"
readme = "README.md"
```

Source `openraft/examples/network-v2-http/Cargo.toml:13`

```toml
license = "MIT OR Apache-2.0"
repository = "https://github.com/databendlabs/openraft"

[dependencies]
```

Source `openraft/examples/network-v2-http/Cargo.toml:26`

```toml
serde_json     = { version = "1.0.57" }
tokio          = { version = "1.35.1", features = ["full"] }

[dev-dependencies]
```

## Verification

Start with `examples/network-v2-http/src/append_reply_test.rs`, `examples/network-v2-http/tests/pre_vote.rs`.

**Change impact.** Check the contract in `raft-kv-log-wal-sm-mem` when changing `network-v2-http`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](30-raft-kv-log-wal-sm-mem.md)
