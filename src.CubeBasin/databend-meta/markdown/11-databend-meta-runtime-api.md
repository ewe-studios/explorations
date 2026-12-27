# databend-meta-runtime-api

Defines the runtime api contract for the metadata service. Check client and server expectations together.

Source `databend-meta/crates/common/runtime-api/Cargo.toml:1`. This page covers `crates/common/runtime-api` at `84ad247d07af`.

## Where the code lives

`crates/common/runtime-api/src/lib.rs`, `crates/common/runtime-api/src/tokio_impl.rs`.

Selected declarations and module names in source order include `tokio`, `tokio_impl`, `tonic`, `BoxFuture`, `TlsConfig`, `ChannelError`, `ClientMetricsApi`, `TrackingData`, `SpawnApi`, `RuntimeApi`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/common/runtime-api"] --> N2["Cargo.toml"] --> N3["databend-meta-runtime-api"]
```

## Dependency boundary

Other manifests here that declare this name include `databend-meta-benchmark`, `databend-meta-client`, `databend-meta-test-harness`, `databend-meta-raft-config`, `databend-meta`, `databend-meta-snapshot-store`, `databend-meta-state-machine`, `databend-meta-store-compat`, `databend-meta-compat-new`, `databend-meta-compat-v1-2-873`, `databend-meta-compat-old`, `databend-meta-compat-v260629-12-0`, `databend-meta-compat-v260629-7-0`.

Declared dependencies include `env_logger`, `log`, `thiserror`, `tokio`, `tonic`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-benchmark"] --> N1["databend-meta-runtime-api"] --> N2["env_logger"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Manifests that reference this package

- [databend-meta / databend-meta-benchmark](03-databend-meta-benchmark.md) · `dependencies` · `crates/common/runtime-api`
- [databend-meta / databend-meta-client](05-databend-meta-client.md) · `dependencies` · `crates/common/runtime-api`
- [databend-meta / databend-meta-compat-new](29-databend-meta-compat-new.md) · `dependencies` · `../../../common/runtime-api`
- [databend-meta / databend-meta-kvapi-tests](07-databend-meta-kvapi-tests.md) · `dev-dependencies` · `crates/common/runtime-api`
- [databend-meta / databend-meta-raft-config](18-databend-meta-raft-config.md) · `dependencies` · `crates/common/runtime-api`
- [databend-meta / databend-meta-snapshot-store](24-databend-meta-snapshot-store.md) · `dependencies` · `crates/common/runtime-api`
- [databend-meta / databend-meta-state-machine](25-databend-meta-state-machine.md) · `dependencies` · `crates/common/runtime-api`
- [databend-meta / databend-meta-store-compat](27-databend-meta-store-compat.md) · `dependencies` · `crates/common/runtime-api`
- [databend-meta / databend-meta-test-harness](12-databend-meta-test-harness.md) · `dependencies` · `crates/common/runtime-api`
- [databend-meta / databend-meta](21-databend-meta.md) · `dependencies` · `crates/common/runtime-api`

## Source coverage

This directory contains 3 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `crates/common/runtime-api/src/lib.rs` · 36 matches
- `crates/common/runtime-api/src/tokio_impl.rs` · 31 matches

## Read the implementation

Source `databend-meta/crates/common/runtime-api/src/lib.rs:15`

```rs
mod tokio_impl;

use std::fmt::Debug;
use std::future::Future;
```

Source `databend-meta/crates/common/runtime-api/src/lib.rs:19`

```rs
use std::net::IpAddr;
use std::pin::Pin;
use std::time::Duration;
```

Source `databend-meta/crates/common/runtime-api/src/lib.rs:23`

```rs
pub use tokio::task::JoinHandle;
pub use tokio_impl::NoopMetrics;
pub use tokio_impl::TokioRuntime;
pub use tonic::transport::Channel;
```

## Verification

**Change impact.** Check the contract in `databend-meta-benchmark` when changing `databend-meta-runtime-api`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](12-databend-meta-test-harness.md)
