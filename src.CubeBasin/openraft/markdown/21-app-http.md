# app-http

An example application HTTP client and server built upon `openraft`.

Source `openraft/examples/app-http/Cargo.toml:1`. This page covers `examples/app-http` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/app-http"] --> N2["Cargo.toml"] --> N3["app-http"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`.

Other manifests here that declare this name include `bench-durable`, `raft-kv-log-wal-sm-mem`, `raft-kv-memstore-dedup`, `raft-kv-memstore-network-v1`, `raft-kv-memstore-weighted-membership`, `raft-kv-memstore`, `raft-kv-rocksdb`, `openraft-jepsen-app`.

Declared dependencies include `openraft`, `bytes`, `http-body-util`, `hyper`, `hyper-util`, `log`, `reqwest`, `serde`, `serde_json`, `tokio`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["bench-durable"] --> N1["app-http"] --> N2["openraft"]
```

## Read the implementation

Source `openraft/examples/app-http/Cargo.toml:1`

```toml
[package]
name = "app-http"
version = "0.1.0"
readme = "README.md"
```

Source `openraft/examples/app-http/Cargo.toml:12`

```toml
keywords = ["raft", "consensus", "network"]
license = "MIT OR Apache-2.0"
repository = "https://github.com/databendlabs/openraft"
```

Source `openraft/examples/app-http/Cargo.toml:23`

```toml
log            = { version = "0.4" }
reqwest        = { version = "0.12.5", features = ["json"] }
serde          = { version = "1.0.114", features = ["derive"] }
serde_json     = { version = "1.0.57" }
```

## Verification

Start with `examples/app-http/src/client/client_test.rs`.

**Change impact.** Check the contract in `bench-durable` when changing `app-http`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](22-dir-transfer.md)
