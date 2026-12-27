# databend-common-metrics

Records engine measurements. Separate these counters from business events.

Source `databend/src/common/metrics/Cargo.toml:1`. This page covers `src/common/metrics` at `7b08e8480d1c`.

## Where the code lives

`src/common/metrics/src/lib.rs`, `src/common/metrics/src/metrics/mod.rs`, `src/common/metrics/src/metrics/auth.rs`, `src/common/metrics/src/metrics/http.rs`, `src/common/metrics/src/metrics/lock.rs`, `src/common/metrics/src/metrics/cache.rs`.

Selected declarations and module names in source order include `VecLabels`, `auth`, `cache`, `cluster`, `external_server`, `http`, `interpreter`, `lock`, `mysql`, `session`, `storage`, `system`, `metrics_incr_auth_jwks_requests_count`, `metrics_observe_auth_jwks_refresh_duration`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/common/metrics"] --> N2["Cargo.toml"] --> N3["databend-common-metrics"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`.

Other manifests here that declare this name include `databend-binaries`, `databend-common-storage`, `databend-meta-runtime`, `databend-common-catalog`, `databend-common-expression`, `databend-query`, `databend-common-sql`, `databend-storages-common-cache`, `databend-storages-common-io`, `databend-common-storages-fuse`, `databend-common-storages-parquet`, `databend-common-users`.

Declared dependencies include `databend-common-base`, `prometheus-client`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-binaries"] --> N1["databend-common-metrics"] --> N2["databend-common-base"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`

### Manifests that reference this package

- [databend / databend-binaries](07-databend-binaries.md) · `dependencies` · `src/common/metrics`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/common/metrics`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/common/metrics`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/common/metrics`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/metrics`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/common/metrics`
- [databend / databend-common-storages-parquet](84-databend-common-storages-parquet.md) · `dependencies` · `src/common/metrics`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/common/metrics`
- [databend / databend-meta-runtime](43-databend-meta-runtime.md) · `dependencies` · `src/common/metrics`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/common/metrics`
- [databend / databend-storages-common-cache](89-databend-storages-common-cache.md) · `dependencies` · `src/common/metrics`
- [databend / databend-storages-common-io](91-databend-storages-common-io.md) · `dependencies` · `src/common/metrics`

## Source coverage

This directory contains 14 tracked paths outside nested package directories. The index found declarations in 13. The following files have the most matches. Counts include fields and test helpers.

- `src/common/metrics/src/metrics/storage.rs` · 311 matches
- `src/common/metrics/src/metrics/interpreter.rs` · 38 matches
- `src/common/metrics/src/metrics/cache.rs` · 31 matches
- `src/common/metrics/src/metrics/external_server.rs` · 23 matches

## Read the implementation

Source `databend/src/common/metrics/src/lib.rs:20`

```rs
mod metrics;

pub type VecLabels = Vec<(&'static str, String)>;
```

Source `databend/src/common/metrics/src/metrics/mod.rs:15`

```rs
pub mod auth;
pub mod cache;
pub mod cluster;
pub mod external_server;
```

Source `databend/src/common/metrics/src/metrics/auth.rs:15`

```rs
use std::sync::LazyLock;
use std::time::Duration;

use databend_common_base::runtime::metrics::FamilyCounter;
```

## Verification

**Change impact.** Check the contract in `databend-binaries` when changing `databend-common-metrics`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](26-databend-common-statistics.md)
