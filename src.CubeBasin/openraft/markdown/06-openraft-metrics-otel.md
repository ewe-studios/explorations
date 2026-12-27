# openraft-metrics-otel

OpenTelemetry metrics integration for Openraft

Source `openraft/metrics-otel/Cargo.toml:1`. This page covers `metrics-otel` at `a327dcadfdf6`.

## Where the code lives

`metrics-otel/src/lib.rs`.

Selected declarations and module names in source order include `Instruments`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["metrics-otel"] --> N2["Cargo.toml"] --> N3["openraft-metrics-otel"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`.

Declared dependencies include `openraft`, `opentelemetry`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["openraft-metrics-otel"] --> N1["openraft"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft](08-openraft.md) · `dependencies` · `../openraft`

## Source coverage

This directory contains 3 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `metrics-otel/src/lib.rs` · 33 matches

## Read the implementation

Source `openraft/metrics-otel/src/lib.rs:94`

```rs
use openraft::metrics::MetricsRecorder;
use opentelemetry::global;
use opentelemetry::metrics::Counter;
use opentelemetry::metrics::Gauge;
```

Source `openraft/metrics-otel/src/lib.rs:98`

```rs
use opentelemetry::metrics::Histogram;
use opentelemetry::metrics::Meter;

const METER_NAME: &str = "openraft";
```

Source `openraft/metrics-otel/src/lib.rs:121`

```rs
pub struct Instruments {
    #[allow(dead_code)]
    meter: Meter,
```

## Verification

**Integration check.** Resolve `openraft` in the environment that builds `openraft-metrics-otel`. Record the version before comparing results across deployments.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](07-openraft-multi.md)
