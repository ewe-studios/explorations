# databend-meta-proto

Protobuf generated types and their extensions for the databend-meta service.

Source `databend-meta/crates/common/proto/Cargo.toml:1`. This page covers `crates/common/proto` at `84ad247d07af`.

## Where the code lives

`crates/common/proto/src/lib.rs`, `crates/common/proto/build.rs`, `crates/common/proto/src/testing.rs`, `crates/common/proto/src/flexible_timestamp.rs`, `crates/common/proto/src/proto_ext/mod.rs`, `crates/common/proto/src/proto_display/mod.rs`.

Selected declarations and module names in source order include `proto_display`, `proto_ext`, `testing`, `protobuf`, `schema_lines`, `ExpressionOrCondition`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/common/proto"] --> N2["Cargo.toml"] --> N3["databend-meta-proto"]
```

## Dependency boundary

Other manifests here that declare this name include `databend-meta-client-types`, `databend-meta-grpc-types`, `databend-meta`.

Declared dependencies include `derive_more`, `display-more`, `map-api`, `prost`, `prost-types`, `state-machine-api`, `tonic`, `tonic-prost`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-client-types"] --> N1["databend-meta-proto"] --> N2["derive_more"]
```

## Read the implementation

Source `databend-meta/crates/common/proto/src/lib.rs:24`

```rs
mod flexible_timestamp;
pub mod proto_display;
pub mod proto_ext;
```

Source `databend-meta/crates/common/proto/build.rs:17`

```rs
use std::env;
use std::path::Path;
use std::path::PathBuf;
```

Source `databend-meta/crates/common/proto/src/testing.rs:19`

```rs
use prost::Message;
use prost_types::DescriptorProto;
use prost_types::EnumDescriptorProto;
use prost_types::FileDescriptorSet;
```

## Verification

**Change impact.** Check the contract in `databend-meta-client-types` when changing `databend-meta-proto`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](11-databend-meta-runtime-api.md)
