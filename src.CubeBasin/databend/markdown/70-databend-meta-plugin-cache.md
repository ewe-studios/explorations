# databend-meta-plugin-cache

A distributed cache implementation that maintains a local view of data stored in a meta-service.

Source `databend/src/meta/plugins/cache/Cargo.toml:1`. This page covers `src/meta/plugins/cache` at `7b08e8480d1c`.

## Where the code lives

`src/meta/plugins/cache/src/lib.rs`, `src/meta/plugins/cache/src/cache.rs`, `src/meta/plugins/cache/src/meta_cache_types.rs`, `src/meta/plugins/cache/src/meta_client_source.rs`.

Selected declarations and module names in source order include `meta_client_source`, `cache`, `Cache`, `MetaCacheTypes`, `MetaClientSource`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/meta/plugins/cache"] --> N2["Cargo.toml"] --> N3["databend-meta-plugin-cache"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta-runtime`.

Other manifests here that declare this name include `databend-common-management`, `databend-common-users`.

Declared dependencies include `async-trait`, `databend-meta-client`, `databend-meta-runtime`, `futures`, `log`, `sub-cache`, `tokio`, `tonic`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-management"] --> N1["databend-meta-plugin-cache"] --> N2["async-trait"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-meta-runtime](43-databend-meta-runtime.md) · `dependencies` · `src/meta/runtime`

### Manifests that reference this package

- [databend / databend-common-management](58-databend-common-management.md) · `dependencies` · `src/meta/plugins/cache`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/meta/plugins/cache`

## Source coverage

This directory contains 11 tracked paths outside nested package directories. The index found declarations in 9. The following files have the most matches. Counts include fields and test helpers.

- `src/meta/plugins/cache/tests/it/refused_watch.rs` · 27 matches
- `src/meta/plugins/cache/src/meta_client_source.rs` · 12 matches
- `src/meta/plugins/cache/src/cache.rs` · 9 matches
- `src/meta/plugins/cache/tests/it/ready_reads.rs` · 8 matches

## Read the implementation

Source `databend/src/meta/plugins/cache/src/lib.rs:98`

```rs
mod cache;
mod meta_cache_types;
pub mod meta_client_source;
```

Source `databend/src/meta/plugins/cache/src/cache.rs:15`

```rs
use std::ops::Deref;
use std::sync::Arc;
use std::time::SystemTime;
use std::time::UNIX_EPOCH;
```

Source `databend/src/meta/plugins/cache/src/meta_cache_types.rs:17`

```rs
use std::future::Future;

use databend_meta_client::runtime_api::SpawnApi;
use databend_meta_client::types::SeqV;
```

## Verification

Start with `src/meta/plugins/cache/tests/it/grpc_cache.rs`, `src/meta/plugins/cache/tests/it/leader.rs`, `src/meta/plugins/cache/tests/it/main.rs`, `src/meta/plugins/cache/tests/it/ready_reads.rs`.

**Change impact.** Check the contract in `databend-common-management` when changing `databend-meta-plugin-cache`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](71-databend-meta-plugin-semaphore.md)
