# log-rocks

An example RocksDB-backed log storage for `openraft`.

Source `openraft/examples/log-rocks/Cargo.toml:1`. This page covers `examples/log-rocks` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/log-rocks"] --> N2["Cargo.toml"] --> N3["log-rocks"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`.

Other manifests here that declare this name include `raft-kv-rocksdb`, `openraft-jepsen-app`.

Declared dependencies include `openraft`, `byteorder`, `futures-util`, `rocksdb`, `serde`, `serde_json`, `tracing`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["raft-kv-rocksdb"] --> N1["log-rocks"] --> N2["openraft"]
```

## Read the implementation

Source `openraft/examples/log-rocks/Cargo.toml:1`

```toml
[package]
name = "log-rocks"
version = "0.1.0"
readme = "README.md"
```

Source `openraft/examples/log-rocks/Cargo.toml:14`

```toml
repository = "https://github.com/databendlabs/openraft"

[dependencies]
openraft = { path = "../../openraft", version = "0.10.2", features = ["serde", "type-alias"] }
```

Source `openraft/examples/log-rocks/Cargo.toml:27`

```toml
openraft = { path = "../../openraft", version = "0.10.2", default-features = false, features = ["proptest"] }
criterion         = { version = "0.8.2" }
openraft-memstore = { path = "../../stores/memstore", version = "0.10.2" }
tempfile          = { version = "3.4.0" }
```

## Verification

**Change impact.** Check the contract in `raft-kv-rocksdb` when changing `log-rocks`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](26-log-wal.md)
