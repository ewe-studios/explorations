# databend-common-meta-store

MetaStore is impl with either a local embedded meta store, or a grpc-client of metasrv

Source `databend/src/meta/store/Cargo.toml:1`. This page covers `src/meta/store` at `7b08e8480d1c`.

## Where the code lives

`src/meta/store/src/lib.rs`, `src/meta/store/src/local.rs`.

Selected declarations and module names in source order include `local`, `WatchStream`, `MetaStoreProvider`, `MetaStore`, `LocalMetaService`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/meta/store"] --> N2["Cargo.toml"] --> N3["databend-common-meta-store"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-tracing`, `databend-meta-plugin-semaphore`, `databend-meta-runtime`.

Other manifests here that declare this name include `databend-meta-binaries`, `databend-common-catalog`, `databend-enterprise-query`, `databend-enterprise-features`, `databend-common-management`, `databend-query`, `databend-common-sql-test-support`, `databend-common-storages-basic`, `databend-common-users`.

Declared dependencies include `anyhow`, `databend-common-tracing`, `databend-meta`, `databend-meta-client`, `databend-meta-plugin-semaphore`, `databend-meta-runtime`, `fastrace`, `futures`, `log`, `tempfile`, `tokio`, `tokio-stream`, `tonic`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-binaries"] --> N1["databend-common-meta-store"] --> N2["anyhow"]
```

## Read the implementation

Source `databend/src/meta/store/src/lib.rs:19`

```rs
use std::future::Future;
use std::ops::Deref;
use std::pin::Pin;
use std::sync::Arc;
```

Source `databend/src/meta/store/src/lib.rs:23`

```rs
use std::time::Duration;
use std::time::SystemTime;
use std::time::UNIX_EPOCH;
```

Source `databend/src/meta/store/src/lib.rs:27`

```rs
use databend_meta::runtime_api::RuntimeApi;
use databend_meta_client::ClientHandle;
use databend_meta_client::MGetKVReq;
use databend_meta_client::MetaGrpcClient;
```

## Verification

Start with `src/meta/store/tests/it/kv_api.rs`, `src/meta/store/tests/it/main.rs`, `src/meta/store/tests/it/semaphore.rs`.

**Change impact.** Check the contract in `databend-meta-binaries` when changing `databend-common-meta-store`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](47-databend-meta-ver.md)
