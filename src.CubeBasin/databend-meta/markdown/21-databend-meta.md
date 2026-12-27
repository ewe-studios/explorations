# databend-meta

distributed meta data service

Source `databend-meta/crates/server/service/Cargo.toml:1`. This page covers `crates/server/service` at `84ad247d07af`.

## Where the code lives

`crates/server/service/src/lib.rs`, `crates/server/service/src/util.rs`, `crates/server/service/src/message.rs`, `crates/server/service/src/network.rs`, `crates/server/service/src/admin_auth.rs`, `crates/server/service/src/credential.rs`.

Selected declarations and module names in source order include `databend_meta_proto`, `raft_config`, `admin_auth`, `api`, `configs`, `grpc_helper`, `message`, `meta_node`, `meta_service`, `raft_client`, `raft_secret`, `raft_transport`, `raft_version`, `store`, `util`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/server/service"] --> N2["Cargo.toml"] --> N3["databend-meta"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta-base`, `databend-meta-grpc-types`, `databend-meta-leveled-store`, `databend-meta-metrics`, `databend-meta-proto`, `databend-meta-raft-config`, `databend-meta-raft-log`, `databend-meta-raft-types`, `databend-meta-runtime-api`, `databend-meta-sled-store`, `databend-meta-snapshot-db`, `databend-meta-snapshot-store`, `databend-meta-state-machine`, `databend-meta-storage-types`, `databend-meta-store-compat`, `databend-meta-types`, `databend-meta-version`.

Other manifests here that declare this name include `databend-meta-test-harness`, `databend-meta-compat-new`, `databend-meta-compat-v1-2-873`, `databend-meta-compat-old`, `databend-meta-compat-v260629-12-0`, `databend-meta-compat-v260629-7-0`.

Declared dependencies include `anyerror`, `anyhow`, `arrow-flight`, `async-trait`, `backon`, `base2histogram`, `chrono`, `databend-base`, `databend-meta-base`, `databend-meta-grpc-types`, `databend-meta-leveled-store`, `databend-meta-metrics`, `databend-meta-proto`, `databend-meta-raft-config`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-test-harness"] --> N1["databend-meta"] --> N2["anyerror"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend-meta / databend-meta-base](14-databend-meta-base.md) · `dependencies` · `crates/server/base`
- [databend-meta / databend-meta-client](05-databend-meta-client.md) · `dev-dependencies` · `crates/client/client`
- [databend-meta / databend-meta-grpc-types](15-databend-meta-grpc-types.md) · `dependencies` · `crates/server/grpc-types`
- [databend-meta / databend-meta-kvapi](08-databend-meta-kvapi.md) · `dev-dependencies` · `crates/client/kvapi`
- [databend-meta / databend-meta-leveled-store](16-databend-meta-leveled-store.md) · `dependencies` · `crates/server/leveled-store`
- [databend-meta / databend-meta-metrics](17-databend-meta-metrics.md) · `dependencies` · `crates/server/metrics`
- [databend-meta / databend-meta-proto](10-databend-meta-proto.md) · `dependencies` · `crates/common/proto`
- [databend-meta / databend-meta-proto](10-databend-meta-proto.md) · `dev-dependencies` · `crates/common/proto`
- [databend-meta / databend-meta-raft-config](18-databend-meta-raft-config.md) · `dependencies` · `crates/server/raft-config`
- [databend-meta / databend-meta-raft-log](19-databend-meta-raft-log.md) · `dependencies` · `crates/server/raft-log`
- [databend-meta / databend-meta-raft-types](20-databend-meta-raft-types.md) · `dependencies` · `crates/server/raft-types`
- [databend-meta / databend-meta-runtime-api](11-databend-meta-runtime-api.md) · `dependencies` · `crates/common/runtime-api`
- [databend-meta / databend-meta-sled-store](22-databend-meta-sled-store.md) · `dependencies` · `crates/server/sled-store`
- [databend-meta / databend-meta-snapshot-db](23-databend-meta-snapshot-db.md) · `dependencies` · `crates/server/snapshot-db`
- [databend-meta / databend-meta-snapshot-store](24-databend-meta-snapshot-store.md) · `dependencies` · `crates/server/snapshot-store`
- [databend-meta / databend-meta-state-machine](25-databend-meta-state-machine.md) · `dependencies` · `crates/server/state-machine`
- [databend-meta / databend-meta-storage-types](26-databend-meta-storage-types.md) · `dependencies` · `crates/server/storage-types`
- [databend-meta / databend-meta-store-compat](27-databend-meta-store-compat.md) · `dependencies` · `crates/server/store-compat`
- [databend-meta / databend-meta-test-harness](12-databend-meta-test-harness.md) · `dev-dependencies` · `crates/common/test-harness`
- [databend-meta / databend-meta-types](28-databend-meta-types.md) · `dependencies` · `crates/server/types`
- [databend-meta / databend-meta-types](28-databend-meta-types.md) · `dev-dependencies` · `crates/server/types`
- [databend-meta / databend-meta-version](13-databend-meta-version.md) · `dependencies` · `crates/common/version`
- [databend-meta / databend-meta-version](13-databend-meta-version.md) · `dev-dependencies` · `crates/common/version`

### Manifests that reference this package

- [databend-meta / databend-meta-compat-new](29-databend-meta-compat-new.md) · `dependencies` · `../../../server/service`
- [databend-meta / databend-meta-test-harness](12-databend-meta-test-harness.md) · `dependencies` · `crates/server/service`

## Source coverage

This directory contains 103 tracked paths outside nested package directories. The index found declarations in 89. The following files have the most matches. Counts include fields and test helpers.

- `crates/server/service/src/meta_node/meta_node_metrics.rs` · 103 matches
- `crates/server/service/src/message.rs` · 92 matches
- `crates/server/service/src/meta_node/meta_node.rs` · 69 matches
- `crates/server/service/src/api/grpc/grpc_service.rs` · 59 matches

## Read the implementation

Source `databend-meta/crates/server/service/src/lib.rs:29`

```rs
pub extern crate databend_meta_grpc_types as grpc_types;
pub extern crate databend_meta_leveled_store as leveled_store;
pub extern crate databend_meta_metrics as metrics;
pub extern crate databend_meta_raft_config as raft_config;
```

Source `databend-meta/crates/server/service/src/lib.rs:33`

```rs
pub extern crate databend_meta_raft_log as log_store;
pub extern crate databend_meta_runtime_api as runtime_api;
pub extern crate databend_meta_sled_store as sled_store;
pub extern crate databend_meta_snapshot_db as snapshot_db;
```

Source `databend-meta/crates/server/service/src/lib.rs:37`

```rs
pub extern crate databend_meta_snapshot_store as snapshot_store;
pub extern crate databend_meta_state_machine as state_machine;
pub extern crate databend_meta_storage_types as storage_types;
pub extern crate databend_meta_store_compat as store_compat;
```

## Verification

Start with `crates/server/service/src/golden_test.rs`, `crates/server/service/tests/it/api/http/cluster_state_test.rs`, `crates/server/service/tests/it/api/http/mod.rs`, `crates/server/service/tests/it/api/mod.rs`.

**Change impact.** Check the contract in `databend-meta-test-harness` when changing `databend-meta`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](22-databend-meta-sled-store.md)
