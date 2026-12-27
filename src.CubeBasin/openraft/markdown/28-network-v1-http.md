# network-v1-http

An example network implementation v1 built upon `openraft`.

Source `openraft/examples/network-v1-http/Cargo.toml:1`. This page covers `examples/network-v1-http` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/network-v1-http"] --> N2["Cargo.toml"] --> N3["network-v1-http"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`, `openraft-legacy`.

Other manifests here that declare this name include `raft-kv-memstore-network-v1`.

Declared dependencies include `openraft`, `openraft-legacy`, `bytes`, `http-body-util`, `hyper`, `hyper-util`, `log`, `reqwest`, `serde`, `serde_json`, `tokio`, `tracing`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["raft-kv-memstore-network-v1"] --> N1["network-v1-http"] --> N2["openraft"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft-legacy](03-openraft-legacy.md) · `dependencies` · `../../legacy`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`

### Manifests that reference this package

- [openraft / raft-kv-memstore-network-v1](33-raft-kv-memstore-network-v1.md) · `dependencies` · `../network-v1-http`

## Source coverage

This directory contains 5 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `examples/network-v1-http/src/server.rs` · 19 matches
- `examples/network-v1-http/src/client.rs` · 15 matches
- `examples/network-v1-http/src/lib.rs` · 2 matches

## Read the implementation

Source `openraft/examples/network-v1-http/Cargo.toml:1`

```toml
[package]
name = "network-v1-http"
version = "0.1.0"
readme = "README.md"
```

Source `openraft/examples/network-v1-http/Cargo.toml:12`

```toml
keywords = ["raft", "consensus", "network"]
license = "MIT OR Apache-2.0"
repository = "https://github.com/databendlabs/openraft"
```

Source `openraft/examples/network-v1-http/Cargo.toml:24`

```toml
log            = { version = "0.4" }
reqwest        = { version = "0.12.5", features = ["json"] }
serde          = { version = "1.0.114", features = ["derive"] }
serde_json     = { version = "1.0.57" }
```

## Verification

**Change impact.** Check the contract in `raft-kv-memstore-network-v1` when changing `network-v1-http`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](29-network-v2-http.md)
