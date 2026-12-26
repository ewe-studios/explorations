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
