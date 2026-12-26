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
