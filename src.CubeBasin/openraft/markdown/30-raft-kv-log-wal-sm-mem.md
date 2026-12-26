# raft-kv-log-wal-sm-mem

An OpenRaft key-value example with a WAL log and in-memory state machine.

Source `openraft/examples/raft-kv-log-wal-sm-mem/Cargo.toml:1`. This page covers `examples/raft-kv-log-wal-sm-mem` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/raft-kv-log-wal-sm-mem"] --> N2["Cargo.toml"] --> N3["raft-kv-log-wal-sm-mem"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `app-http`, `log-wal`, `network-v2-http`, `openraft`, `sm-mem`, `types-kv`.

Other manifests here that declare this name include `bench-durable`.

Declared dependencies include `app-http`, `log-wal`, `network-v2-http`, `openraft`, `sm-mem`, `types-kv`, `clap`, `tokio`, `tracing-subscriber`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["bench-durable"] --> N1["raft-kv-log-wal-sm-mem"] --> N2["app-http"]
```

## Read the implementation

Source `openraft/examples/raft-kv-log-wal-sm-mem/Cargo.toml:1`

```toml
[package]
name = "raft-kv-log-wal-sm-mem"
version = "0.1.0"
```

Source `openraft/examples/raft-kv-log-wal-sm-mem/Cargo.toml:12`

```toml
license = "MIT OR Apache-2.0"
repository = "https://github.com/databendlabs/openraft"

[dependencies]
```

Source `openraft/examples/raft-kv-log-wal-sm-mem/Cargo.toml:24`

```toml
tokio              = { version = "1.35.1", features = ["full"] }
tracing-subscriber = { version = "0.3.0", features = ["env-filter"] }

[dev-dependencies]
```

## Verification

Start with `examples/raft-kv-log-wal-sm-mem/tests/cluster/main.rs`, `examples/raft-kv-log-wal-sm-mem/tests/cluster/test_cluster.rs`, `examples/raft-kv-log-wal-sm-mem/tests/cluster/test_restart.rs`.

**Change impact.** Check the contract in `bench-durable` when changing `raft-kv-log-wal-sm-mem`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](31-raft-kv-memstore-dedup.md)
