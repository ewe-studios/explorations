# openraft

Implements the Raft node, replication engine and storage contracts.

Source `openraft/openraft/Cargo.toml:1`. This page covers `openraft` at `a327dcadfdf6`.

## Where the code lives

`openraft/src/lib.rs`, `openraft/src/raft/api/app.rs`, `openraft/src/core/sm/worker.rs`, `openraft/src/core/heartbeat/worker.rs`, `openraft/src/node.rs`, `openraft/src/stats.rs`.

Selected declarations and module names in source order include `base`, `compat`, `docs`, `entry`, `errors`, `impls`, `log_id`, `membership`, `metrics`, `network`, `raft`, `stats`, `storage`, `testing`, `timestamp`, `type_config`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["openraft"] --> N2["Cargo.toml"] --> N3["openraft"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft-rt`, `openraft-rt-tokio`, `openraft-macros`.

Other manifests here that declare this name include `bench-compio-idle-spin`, `bench-durable`, `bench-grpc-groups`, `bench-idle-groups`, `bench-minimal`, `app-http`, `log-fjall`, `log-mem`, `log-rocks`, `log-wal`, `multi-raft-kv`, `network-v1-http`, `network-v2-http`, `raft-kv-log-wal-sm-mem`, `raft-kv-memstore-dedup`, `raft-kv-memstore-grpc`, `raft-kv-memstore-network-v1`, `raft-kv-memstore-opendal-snapshot-data`, `raft-kv-memstore-single-threaded`, `raft-kv-memstore-weighted-membership`, `raft-kv-memstore`, `raft-kv-rkyv`, `raft-kv-rocksdb`, `sm-fjall`, `sm-mem`, `sm-rocks`, `openraft-jepsen-app`, `openraft-legacy`, `openraft-membership`, `openraft-metrics-otel`, `openraft-multi`, `openraft-memstore-custom-node-id`, `openraft-memstore`, `tests-turmoil`, `tests`.

Declared dependencies include `openraft-rt`, `openraft-rt-tokio`, `openraft-macros`, `anyerror`, `anyhow`, `backoff-series`, `base2histogram`, `clap`, `derive_more`, `display-more`, `futures-util`, `itertools`, `maplit`, `pin-project-lite`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["bench-compio-idle-spin"] --> N1["openraft"] --> N2["openraft-rt"]
```

## Read the implementation

Source `openraft/openraft/src/lib.rs:29`

```rs
mod deprecated_features;

/// Deprecated: use `openraft::macros` instead. Will be removed in the next release.
pub extern crate openraft_macros;
```

Source `openraft/openraft/src/lib.rs:33`

```rs
pub extern crate openraft_macros as macros;
pub extern crate openraft_rt as rt;

mod config;
```

Source `openraft/openraft/src/lib.rs:37`

```rs
mod core;
mod display_ext;
mod node;
mod progress;
```

## Verification

Start with `openraft/src/batch/inline_batch/inline_batch_prop_test.rs`, `openraft/src/config/config_clap_test.rs`, `openraft/src/config/config_prop_test.rs`, `openraft/src/config/config_test.rs`.

**Change impact.** Check the contract in `bench-compio-idle-spin` when changing `openraft`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](09-openraft-rt-compio.md)
