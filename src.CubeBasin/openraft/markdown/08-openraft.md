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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft-macros](04-openraft-macros.md) · `dependencies` · `../macros`
- [openraft / openraft-rt-tokio](12-openraft-rt-tokio.md) · `dependencies` · `../rt-tokio`
- [openraft / openraft-rt-tokio](12-openraft-rt-tokio.md) · `dev-dependencies` · `../rt-tokio`
- [openraft / openraft-rt](13-openraft-rt.md) · `dependencies` · `../rt`

### Manifests that reference this package

- [openraft / app-http](21-app-http.md) · `dependencies` · `../../openraft`
- [openraft / bench-compio-idle-spin](16-bench-compio-idle-spin.md) · `dependencies` · `../../openraft`
- [openraft / bench-durable](17-bench-durable.md) · `dependencies` · `../../openraft`
- [openraft / bench-grpc-groups](18-bench-grpc-groups.md) · `dependencies` · `../../openraft`
- [openraft / bench-idle-groups](19-bench-idle-groups.md) · `dependencies` · `../../openraft`
- [openraft / bench-minimal](20-bench-minimal.md) · `dependencies` · `../../openraft`
- [openraft / bench-minimal](20-bench-minimal.md) · `dev-dependencies` · `../../openraft`
- [openraft / log-fjall](23-log-fjall.md) · `dependencies` · `../../openraft`
- [openraft / log-fjall](23-log-fjall.md) · `dev-dependencies` · `../../openraft`
- [openraft / log-mem](24-log-mem.md) · `dependencies` · `../../openraft`
- [openraft / log-mem](24-log-mem.md) · `dev-dependencies` · `../../openraft`
- [openraft / log-rocks](25-log-rocks.md) · `dependencies` · `../../openraft`
- [openraft / log-rocks](25-log-rocks.md) · `dev-dependencies` · `../../openraft`
- [openraft / log-wal](26-log-wal.md) · `dependencies` · `../../openraft`
- [openraft / log-wal](26-log-wal.md) · `dev-dependencies` · `../../openraft`
- [openraft / multi-raft-kv](27-multi-raft-kv.md) · `dependencies` · `../../openraft`
- [openraft / network-v1-http](28-network-v1-http.md) · `dependencies` · `../../openraft`
- [openraft / network-v2-http](29-network-v2-http.md) · `dependencies` · `../../openraft`
- [openraft / openraft-jepsen-app](44-openraft-jepsen-app.md) · `dependencies` · `../../openraft`
- [openraft / openraft-legacy](03-openraft-legacy.md) · `dependencies` · `../openraft`
- [openraft / openraft-legacy](03-openraft-legacy.md) · `dev-dependencies` · `../openraft`
- [openraft / openraft-membership](05-openraft-membership.md) · `dependencies` · `../openraft`
- [openraft / openraft-memstore-custom-node-id](45-openraft-memstore-custom-node-id.md) · `dependencies` · `../../openraft`
- [openraft / openraft-memstore-custom-node-id](45-openraft-memstore-custom-node-id.md) · `dev-dependencies` · `../../openraft`
- [openraft / openraft-memstore](46-openraft-memstore.md) · `dependencies` · `../../openraft`
- [openraft / openraft-memstore](46-openraft-memstore.md) · `dev-dependencies` · `../../openraft`
- [openraft / openraft-metrics-otel](06-openraft-metrics-otel.md) · `dependencies` · `../openraft`
- [openraft / openraft-multi](07-openraft-multi.md) · `dependencies` · `../openraft`
- [openraft / raft-kv-log-wal-sm-mem](30-raft-kv-log-wal-sm-mem.md) · `dependencies` · `../../openraft`
- [openraft / raft-kv-memstore-dedup](31-raft-kv-memstore-dedup.md) · `dependencies` · `../../openraft`
- [openraft / raft-kv-memstore-grpc](32-raft-kv-memstore-grpc.md) · `dependencies` · `../../openraft`
- [openraft / raft-kv-memstore-network-v1](33-raft-kv-memstore-network-v1.md) · `dependencies` · `../../openraft`
- [openraft / raft-kv-memstore-opendal-snapshot-data](34-raft-kv-memstore-opendal-snapshot-data.md) · `dependencies` · `../../openraft`
- [openraft / raft-kv-memstore-single-threaded](35-raft-kv-memstore-single-threaded.md) · `dependencies` · `../../openraft`
- [openraft / raft-kv-memstore-weighted-membership](36-raft-kv-memstore-weighted-membership.md) · `dependencies` · `../../openraft`
- [openraft / raft-kv-memstore](37-raft-kv-memstore.md) · `dependencies` · `../../openraft`
- [openraft / raft-kv-rkyv](38-raft-kv-rkyv.md) · `dependencies` · `../../openraft`
- [openraft / raft-kv-rkyv](38-raft-kv-rkyv.md) · `dev-dependencies` · `../../openraft`
- [openraft / raft-kv-rocksdb](39-raft-kv-rocksdb.md) · `dependencies` · `../../openraft`
- [openraft / sm-fjall](40-sm-fjall.md) · `dependencies` · `../../openraft`
- [openraft / sm-mem](41-sm-mem.md) · `dependencies` · `../../openraft`
- [openraft / sm-rocks](42-sm-rocks.md) · `dependencies` · `../../openraft`
- [openraft / tests-turmoil](14-tests-turmoil.md) · `dependencies` · `../openraft`
- [openraft / tests](15-tests.md) · `dependencies` · `../openraft`

## Source coverage

This directory contains 588 tracked paths outside nested package directories. The index found declarations in 489. The following files have the most matches. Counts include fields and test helpers.

- `openraft/src/core/raft_core.rs` · 128 matches
- `openraft/src/errors/mod.rs` · 105 matches
- `openraft/src/config/config.rs` · 93 matches
- `openraft/src/core/sm/worker/worker_test.rs` · 84 matches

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
