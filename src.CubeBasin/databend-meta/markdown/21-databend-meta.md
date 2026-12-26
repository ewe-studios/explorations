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
