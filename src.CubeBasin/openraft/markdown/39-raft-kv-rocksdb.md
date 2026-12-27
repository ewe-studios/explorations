# raft-kv-rocksdb

An example distributed key-value store built upon `openraft`.

Source `openraft/examples/raft-kv-rocksdb/Cargo.toml:1`. This page covers `examples/raft-kv-rocksdb` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/raft-kv-rocksdb"] --> N2["Cargo.toml"] --> N3["raft-kv-rocksdb"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `app-http`, `dir-transfer`, `log-rocks`, `network-v2-http`, `openraft`, `sm-rocks`, `types-kv`.

Other manifests here that declare this name include `bench-durable`.

Declared dependencies include `app-http`, `dir-transfer`, `log-rocks`, `network-v2-http`, `openraft`, `sm-rocks`, `types-kv`, `bytes`, `clap`, `futures`, `http-body-util`, `hyper`, `hyper-util`, `reqwest`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["bench-durable"] --> N1["raft-kv-rocksdb"] --> N2["app-http"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / app-http](21-app-http.md) · `dependencies` · `../app-http`
- [openraft / dir-transfer](22-dir-transfer.md) · `dependencies` · `../dir-transfer`
- [openraft / log-rocks](25-log-rocks.md) · `dependencies` · `../log-rocks`
- [openraft / network-v2-http](29-network-v2-http.md) · `dependencies` · `../network-v2-http`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`
- [openraft / sm-rocks](42-sm-rocks.md) · `dependencies` · `../sm-rocks`
- [openraft / types-kv](43-types-kv.md) · `dependencies` · `../types-kv`

### Manifests that reference this package

- [openraft / bench-durable](17-bench-durable.md) · `dependencies` · `../../examples/raft-kv-rocksdb`

## Source coverage

This directory contains 22 tracked paths outside nested package directories. The index found declarations in 20. The following files have the most matches. Counts include fields and test helpers.

- `examples/raft-kv-rocksdb/tests/cluster/node.rs` · 38 matches
- `examples/raft-kv-rocksdb/test-cluster.sh` · 21 matches
- `examples/raft-kv-rocksdb/src/network/client.rs` · 18 matches
- `examples/raft-kv-rocksdb/src/lib.rs` · 18 matches

## Read the implementation

Source `openraft/examples/raft-kv-rocksdb/Cargo.toml:1`

```toml
[package]
name = "raft-kv-rocksdb"
version = "0.1.0"
readme = "README.md"
```

Source `openraft/examples/raft-kv-rocksdb/Cargo.toml:19`

```toml
name = "raft-key-value-rocks"
path = "src/bin/main.rs"

[dependencies]
```

Source `openraft/examples/raft-kv-rocksdb/Cargo.toml:37`

```toml
reqwest            = { version = "0.12.5", features = ["json", "stream"] }
rmp-serde          = { version = "1.3.0" }
serde              = { version = "1.0.114", features = ["derive"] }
serde_json         = { version = "1.0.57" }
```

## Verification

Start with `examples/raft-kv-rocksdb/tests/cluster/main.rs`, `examples/raft-kv-rocksdb/tests/cluster/node.rs`, `examples/raft-kv-rocksdb/tests/cluster/snapshot_transfer.rs`, `examples/raft-kv-rocksdb/tests/cluster/test_cluster.rs`.

**Change impact.** Check the contract in `bench-durable` when changing `raft-kv-rocksdb`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](40-sm-fjall.md)
