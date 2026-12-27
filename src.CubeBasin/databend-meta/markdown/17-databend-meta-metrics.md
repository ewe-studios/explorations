# databend-meta-metrics

Prometheus metrics for databend-meta

Source `databend-meta/crates/server/metrics/Cargo.toml:1`. This page covers `crates/server/metrics` at `84ad247d07af`.

## Where the code lives

`crates/server/metrics/src/lib.rs`, `crates/server/metrics/src/registry.rs`, `crates/server/metrics/src/meta_metrics.rs`.

Selected declarations and module names in source order include `meta_metrics`, `load_global_registry`, `server_metrics`, `raft_metrics`, `network_metrics`, `admin_metrics`, `InFlightMetrics`, `InFlightRead`, `InFlightWrite`, `ProposalPending`, `meta_metrics_to_prometheus_string`, `meta_metrics_to_metric_set`, `SnapshotBuilding`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/server/metrics"] --> N2["Cargo.toml"] --> N3["databend-meta-metrics"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta-raft-log`, `databend-meta-types`.

Other manifests here that declare this name include `databend-meta`, `databend-meta-state-machine`.

Declared dependencies include `databend-base`, `databend-meta-raft-log`, `databend-meta-types`, `log`, `prometheus-client`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta"] --> N1["databend-meta-metrics"] --> N2["databend-base"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend-meta / databend-meta-raft-log](19-databend-meta-raft-log.md) · `dependencies` · `crates/server/raft-log`
- [databend-meta / databend-meta-types](28-databend-meta-types.md) · `dependencies` · `crates/server/types`

### Manifests that reference this package

- [databend-meta / databend-meta-state-machine](25-databend-meta-state-machine.md) · `dependencies` · `crates/server/metrics`
- [databend-meta / databend-meta](21-databend-meta.md) · `dependencies` · `crates/server/metrics`

## Source coverage

This directory contains 4 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `crates/server/metrics/src/meta_metrics.rs` · 15 matches
- `crates/server/metrics/src/registry.rs` · 2 matches
- `crates/server/metrics/src/lib.rs` · 2 matches

## Read the implementation

Source `databend-meta/crates/server/metrics/src/lib.rs:19`

```rs
mod meta_metrics;
mod registry;

pub use meta_metrics::InFlightRead;
```

Source `databend-meta/crates/server/metrics/src/registry.rs:15`

```rs
use std::sync::LazyLock;
use std::sync::Mutex;
use std::sync::MutexGuard;
```

Source `databend-meta/crates/server/metrics/src/meta_metrics.rs:28`

```rs
use std::time::Instant;

use databend_base::counter;
use prometheus_client::encoding::protobuf::encode as protobuf_encode;
```

## Verification

**Change impact.** Check the contract in `databend-meta` when changing `databend-meta-metrics`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](18-databend-meta-raft-config.md)
