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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-tracing](29-databend-common-tracing.md) · `dependencies` · `src/common/tracing`
- [databend / databend-meta-plugin-semaphore](71-databend-meta-plugin-semaphore.md) · `dependencies` · `src/meta/plugins/semaphore`
- [databend / databend-meta-runtime](43-databend-meta-runtime.md) · `dependencies` · `src/meta/runtime`

### Manifests that reference this package

- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/meta/store`
- [databend / databend-common-management](58-databend-common-management.md) · `dependencies` · `src/meta/store`
- [databend / databend-common-meta-api](33-databend-common-meta-api.md) · `dev-dependencies` · `src/meta/store`
- [databend / databend-common-meta-schema-api-tests](45-databend-common-meta-schema-api-tests.md) · `dev-dependencies` · `src/meta/store`
- [databend / databend-common-sql-test-support](76-databend-common-sql-test-support.md) · `dependencies` · `src/meta/store`
- [databend / databend-common-storages-basic](77-databend-common-storages-basic.md) · `dependencies` · `src/meta/store`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/meta/store`
- [databend / databend-enterprise-features](54-databend-enterprise-features.md) · `dependencies` · `src/meta/store`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/meta/store`
- [databend / databend-meta-binaries](36-databend-meta-binaries.md) · `dependencies` · `src/meta/store`
- [databend / databend-meta-kv-tests](39-databend-meta-kv-tests.md) · `dev-dependencies` · `src/meta/store`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/meta/store`

## Source coverage

This directory contains 6 tracked paths outside nested package directories. The index found declarations in 5. The following files have the most matches. Counts include fields and test helpers.

- `src/meta/store/src/lib.rs` · 24 matches
- `src/meta/store/src/local.rs` · 21 matches
- `src/meta/store/tests/it/kv_api.rs` · 5 matches
- `src/meta/store/tests/it/main.rs` · 2 matches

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
