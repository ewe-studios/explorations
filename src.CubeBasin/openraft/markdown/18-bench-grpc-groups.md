# bench-grpc-groups

Measure Raft groups whose members run in separate processes and talk over gRPC, in steady operation and through the crash, the hang or the partition of a node

Source `openraft/benchmarks/grpc-groups/Cargo.toml:1`. This page covers `benchmarks/grpc-groups` at `a327dcadfdf6`.

## Where the code lives

`benchmarks/grpc-groups/src/main.rs`, `benchmarks/grpc-groups/build.rs`, `benchmarks/grpc-groups/src/node.rs`, `benchmarks/grpc-groups/src/clock.rs`, `benchmarks/grpc-groups/src/phase.rs`, `benchmarks/grpc-groups/src/ready.rs`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["benchmarks/grpc-groups"] --> N2["Cargo.toml"] --> N3["bench-grpc-groups"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`, `openraft-multi`, `raft-kv-memstore-grpc`.

Declared dependencies include `openraft`, `openraft-multi`, `raft-kv-memstore-grpc`, `anyhow`, `base2histogram`, `clap`, `futures`, `libc`, `prost`, `tokio`, `tonic`, `tonic-prost`, `tracing`, `tracing-subscriber`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["bench-grpc-groups"] --> N1["openraft"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft-multi](07-openraft-multi.md) · `dependencies` · `../../multiraft`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`
- [openraft / raft-kv-memstore-grpc](32-raft-kv-memstore-grpc.md) · `dependencies` · `../../examples/raft-kv-memstore-grpc`

## Source coverage

This directory contains 34 tracked paths outside nested package directories. The index found declarations in 31. The following files have the most matches. Counts include fields and test helpers.

- `benchmarks/grpc-groups/src/main.rs` · 35 matches
- `benchmarks/grpc-groups/src/admin_service.rs` · 35 matches
- `benchmarks/grpc-groups/src/router.rs` · 30 matches
- `benchmarks/grpc-groups/src/driver.rs` · 27 matches

## Read the implementation

Source `openraft/benchmarks/grpc-groups/src/main.rs:5`

```rs
mod admin_service;
mod append_batcher;
mod batching;
mod clock;
```

Source `openraft/benchmarks/grpc-groups/build.rs:1`

```rs
fn main() -> Result<(), Box<dyn std::error::Error>> {
    println!("cargo:rerun-if-changed=proto");

    // Use the vendored protoc binary so builds need no system protoc install.
```

Source `openraft/benchmarks/grpc-groups/src/node.rs:1`

```rs
use std::io::Read;
use std::io::Write;
use std::sync::Arc;
use std::sync::OnceLock;
```

## Verification

Start with `benchmarks/grpc-groups/tests/scenarios.rs`.

**Integration check.** Resolve `openraft` in the environment that builds `bench-grpc-groups`. Record the version before comparing results across deployments.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](19-bench-idle-groups.md)
