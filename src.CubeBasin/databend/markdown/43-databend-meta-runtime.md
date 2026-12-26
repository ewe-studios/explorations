# databend-meta-runtime

Runtime adapter for meta-service using databend-common-base

Source `databend/src/meta/runtime/Cargo.toml:1`. This page covers `src/meta/runtime` at `7b08e8480d1c`.

## Where the code lives

`src/meta/runtime/src/lib.rs`, `src/meta/runtime/src/metrics.rs`, `src/meta/runtime/src/client_bridge.rs`, `src/meta/runtime/src/in_process_grpc.rs`.

Selected declarations and module names in source order include `in_process_grpc`, `metrics`, `DatabendRuntime`, `DatabendMetrics`, `InProcessGrpcStream`, `InProcessGrpcEndpoint`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/meta/runtime"] --> N2["Cargo.toml"] --> N3["databend-meta-runtime"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-grpc`, `databend-common-metrics`, `databend-common-tracing`.

Other manifests here that declare this name include `databend-bendsave`, `databend-meta-binaries`, `databend-common-meta-control`, `databend-meta-plugin-cache`, `databend-meta-plugin-semaphore`, `databend-common-meta-store`, `databend-common-management`, `databend-query`.

Declared dependencies include `databend-common-base`, `databend-common-grpc`, `databend-common-metrics`, `databend-common-tracing`, `databend-meta`, `databend-meta-client`, `fastrace`, `hyper-util`, `tokio`, `tonic`, `tower`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-bendsave"] --> N1["databend-meta-runtime"] --> N2["databend-common-base"]
```

## Read the implementation

Source `databend/src/meta/runtime/src/lib.rs:23`

```rs
mod client_bridge;
mod in_process_grpc;
mod metrics;
```

Source `databend/src/meta/runtime/src/lib.rs:27`

```rs
use std::future::Future;
use std::net::IpAddr;
use std::str::FromStr;
use std::sync::Arc;
```

Source `databend/src/meta/runtime/src/lib.rs:31`

```rs
use std::time::Duration;

use databend_common_base::runtime;
use databend_common_grpc::DNSService;
```

## Verification

**Change impact.** Check the contract in `databend-bendsave` when changing `databend-meta-runtime`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](44-databend-common-meta-schema-api-test-suite.md)
