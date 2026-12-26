# log-wal

An example write-ahead-log backed log storage for `openraft`.

Source `openraft/examples/log-wal/Cargo.toml:1`. This page covers `examples/log-wal` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/log-wal"] --> N2["Cargo.toml"] --> N3["log-wal"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`.

Other manifests here that declare this name include `bench-durable`, `raft-kv-log-wal-sm-mem`.

Declared dependencies include `openraft`, `raft-log`, `rmp-serde`, `serde`, `tokio`, `tracing`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["bench-durable"] --> N1["log-wal"] --> N2["openraft"]
```

## Read the implementation

Source `openraft/examples/log-wal/Cargo.toml:1`

```toml
[package]
name = "log-wal"
version = "0.1.0"
readme = "README.md"
```

Source `openraft/examples/log-wal/Cargo.toml:12`

```toml
keywords = ["raft", "consensus"]
license = "MIT OR Apache-2.0"
repository = "https://github.com/databendlabs/openraft"
```

Source `openraft/examples/log-wal/Cargo.toml:24`

```toml

[dev-dependencies]
openraft = { path = "../../openraft", version = "0.10.2", default-features = false, features = ["proptest"] }
openraft-memstore = { path = "../../stores/memstore", version = "0.10.2" }
```

## Verification

Start with `examples/log-wal/src/codec/codec_test.rs`.

**Change impact.** Check the contract in `bench-durable` when changing `log-wal`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](27-multi-raft-kv.md)
