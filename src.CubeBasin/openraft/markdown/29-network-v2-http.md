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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / log-mem](24-log-mem.md) · `dev-dependencies` · `../log-mem`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`
- [openraft / sm-mem](41-sm-mem.md) · `dev-dependencies` · `../sm-mem`
- [openraft / types-kv](43-types-kv.md) · `dev-dependencies` · `../types-kv`

### Manifests that reference this package

- [openraft / openraft-jepsen-app](44-openraft-jepsen-app.md) · `dependencies` · `../../examples/network-v2-http`
- [openraft / raft-kv-log-wal-sm-mem](30-raft-kv-log-wal-sm-mem.md) · `dependencies` · `../network-v2-http`
- [openraft / raft-kv-memstore-dedup](31-raft-kv-memstore-dedup.md) · `dependencies` · `../network-v2-http`
- [openraft / raft-kv-memstore-weighted-membership](36-raft-kv-memstore-weighted-membership.md) · `dependencies` · `../network-v2-http`
- [openraft / raft-kv-memstore](37-raft-kv-memstore.md) · `dependencies` · `../network-v2-http`
- [openraft / raft-kv-rocksdb](39-raft-kv-rocksdb.md) · `dependencies` · `../network-v2-http`

## Source coverage

This directory contains 7 tracked paths outside nested package directories. The index found declarations in 5. The following files have the most matches. Counts include fields and test helpers.

- `examples/network-v2-http/src/server.rs` · 26 matches
- `examples/network-v2-http/src/client.rs` · 18 matches
- `examples/network-v2-http/src/lib.rs` · 4 matches
- `examples/network-v2-http/src/append_reply_test.rs` · 3 matches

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
