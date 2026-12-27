# databend-meta-client-types

This crate defines data types used in meta data storage service.

Source `databend-meta/crates/client/types/Cargo.toml:1`. This page covers `crates/client/types` at `84ad247d07af`.

## Where the code lives

`crates/client/types/src/lib.rs`, `crates/client/types/src/cluster.rs`, `crates/client/types/src/raft_types.rs`, `crates/client/types/src/grpc_helper.rs`, `crates/client/types/src/errors/mod.rs`, `crates/client/types/src/proto_ext/mod.rs`.

Selected declarations and module names in source order include `errors`, `proto_ext`, `raft_types`, `anyerror`, `cluster`, `databend_meta_client_base`, `databend_meta_proto`, `map_api`, `protobuf`, `match_seq`, `state_machine_api`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/client/types"] --> N2["Cargo.toml"] --> N3["databend-meta-client-types"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta-client-base`, `databend-meta-proto`.

Other manifests here that declare this name include `databend-meta-client`, `databend-meta-kvapi-test-suite`, `databend-meta-kvapi`.

Declared dependencies include `anyerror`, `databend-meta-client-base`, `databend-meta-proto`, `log`, `map-api`, `openraft`, `serde`, `serde_json`, `state-machine-api`, `thiserror`, `tokio`, `tonic`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-client"] --> N1["databend-meta-client-types"] --> N2["anyerror"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend-meta / databend-meta-client-base](04-databend-meta-client-base.md) · `dependencies` · `crates/client/base`
- [databend-meta / databend-meta-proto](10-databend-meta-proto.md) · `dependencies` · `crates/common/proto`

### Manifests that reference this package

- [databend-meta / databend-meta-client](05-databend-meta-client.md) · `dependencies` · `crates/client/types`
- [databend-meta / databend-meta-kvapi-test-suite](06-databend-meta-kvapi-test-suite.md) · `dependencies` · `crates/client/types`
- [databend-meta / databend-meta-kvapi](08-databend-meta-kvapi.md) · `dependencies` · `crates/client/types`

## Source coverage

This directory contains 19 tracked paths outside nested package directories. The index found declarations in 17. The following files have the most matches. Counts include fields and test helpers.

- `crates/client/types/src/raft_types.rs` · 68 matches
- `crates/client/types/src/errors/meta_network_errors.rs` · 26 matches
- `crates/client/types/src/cluster.rs` · 24 matches
- `crates/client/types/src/errors/meta_api_errors.rs` · 20 matches

## Read the implementation

Source `databend-meta/crates/client/types/src/lib.rs:21`

```rs
mod cluster;
mod grpc_helper;

pub mod errors;
```

Source `databend-meta/crates/client/types/src/lib.rs:25`

```rs
pub mod proto_ext;
pub mod raft_types;

// The base types are the client's own copies, from `databend-meta-client-base`,
```

Source `databend-meta/crates/client/types/src/lib.rs:30`

```rs
pub use anyerror;
pub use cluster::NodeInfo;
pub use cluster::NodeType;
pub use databend_meta_client_base::Change;
```

## Verification

Start with `crates/client/types/tests/it/cluster.rs`, `crates/client/types/tests/it/error_types.rs`, `crates/client/types/tests/it/main.rs`.

**Change impact.** Check the contract in `databend-meta-client` when changing `databend-meta-client-types`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](10-databend-meta-proto.md)
