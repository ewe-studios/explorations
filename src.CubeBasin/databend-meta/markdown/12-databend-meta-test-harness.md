# databend-meta-test-harness

Test harness and utilities for meta-service integration tests

Source `databend-meta/crates/common/test-harness/Cargo.toml:1`. This page covers `crates/common/test-harness` at `84ad247d07af`.

## Where the code lives

`crates/common/test-harness/src/lib.rs`, `crates/common/test-harness/src/port.rs`, `crates/common/test-harness/src/harness.rs`, `crates/common/test-harness/src/service.rs`, `crates/common/test-harness/src/snapshot_logs.rs`.

Selected declarations and module names in source order include `databend_meta_runtime_api`, `harness`, `port`, `service`, `snapshot_logs`, `reserve_port`, `meta_service_test_harness`, `meta_service_test_harness_sync`, `start_metasrv`, `start_metasrv_with_context`, `start_metasrv_cluster`, `MetaSrvTestContext`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/common/test-harness"] --> N2["Cargo.toml"] --> N3["databend-meta-test-harness"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta`, `databend-meta-raft-types`, `databend-meta-runtime-api`, `databend-meta-types`.

Other manifests here that declare this name include `databend-meta-benchmark`.

Declared dependencies include `anyhow`, `databend-meta`, `databend-meta-raft-types`, `databend-meta-runtime-api`, `databend-meta-types`, `fastrace`, `log`, `maplit`, `openraft`, `tempfile`, `tokio`, `tonic`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-benchmark"] --> N1["databend-meta-test-harness"] --> N2["anyhow"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend-meta / databend-meta-raft-types](20-databend-meta-raft-types.md) · `dependencies` · `crates/server/raft-types`
- [databend-meta / databend-meta-runtime-api](11-databend-meta-runtime-api.md) · `dependencies` · `crates/common/runtime-api`
- [databend-meta / databend-meta-types](28-databend-meta-types.md) · `dependencies` · `crates/server/types`
- [databend-meta / databend-meta](21-databend-meta.md) · `dependencies` · `crates/server/service`

### Manifests that reference this package

- [databend-meta / databend-meta-benchmark](03-databend-meta-benchmark.md) · `dependencies` · `crates/common/test-harness`
- [databend-meta / databend-meta-kvapi-tests](07-databend-meta-kvapi-tests.md) · `dev-dependencies` · `crates/common/test-harness`
- [databend-meta / databend-meta](21-databend-meta.md) · `dev-dependencies` · `crates/common/test-harness`

## Source coverage

This directory contains 6 tracked paths outside nested package directories. The index found declarations in 5. The following files have the most matches. Counts include fields and test helpers.

- `crates/common/test-harness/src/service.rs` · 14 matches
- `crates/common/test-harness/src/harness.rs` · 5 matches
- `crates/common/test-harness/src/lib.rs` · 4 matches
- `crates/common/test-harness/src/snapshot_logs.rs` · 1 matches

## Read the implementation

Source `databend-meta/crates/common/test-harness/src/lib.rs:24`

```rs
mod harness;
mod port;
mod service;
mod snapshot_logs;
```

Source `databend-meta/crates/common/test-harness/src/port.rs:15`

```rs
use std::net::Ipv4Addr;
use std::net::TcpListener;
use std::net::TcpStream;
```

Source `databend-meta/crates/common/test-harness/src/harness.rs:15`

```rs
use std::sync::Once;

use databend_meta_runtime_api::SpawnApi;
use fastrace::prelude::*;
```

## Verification

**Change impact.** Check the contract in `databend-meta-benchmark` when changing `databend-meta-test-harness`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](13-databend-meta-version.md)
