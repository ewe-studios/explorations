# databend-common-component

Reusable query-side components for simple cross-boundary communication.

Source `databend/src/query/common/component/Cargo.toml:1`. This page covers `src/query/common/component` at `7b08e8480d1c`.

## Where the code lives

`src/query/common/component/src/lib.rs`, `src/query/common/component/src/copy.rs`, `src/query/common/component/src/fragment.rs`, `src/query/common/component/src/mutation.rs`, `src/query/common/component/src/broadcast.rs`, `src/query/common/component/src/result_cache.rs`.

Selected declarations and module names in source order include `broadcast`, `copy`, `fragment`, `mutation`, `read_block_thresholds`, `result_cache`, `segment_locations`, `CopyState`, `FragmentId`, `MutationState`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/common/component"] --> N2["Cargo.toml"] --> N3["databend-common-component"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-exception`, `databend-common-expression`, `databend-common-meta-app`, `databend-common-pipeline`, `databend-common-storage`, `databend-storages-common-table-meta`.

Other manifests here that declare this name include `databend-common-catalog`, `databend-query`.

Declared dependencies include `async-channel`, `dashmap`, `databend-common-exception`, `databend-common-expression`, `databend-common-meta-app`, `databend-common-pipeline`, `databend-common-storage`, `databend-storages-common-table-meta`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-catalog"] --> N1["databend-common-component"] --> N2["async-channel"]
```

## Read the implementation

Source `databend/src/query/common/component/src/lib.rs:25`

```rs
mod broadcast;
mod copy;
mod fragment;
mod mutation;
```

Source `databend/src/query/common/component/src/copy.rs:15`

```rs
use std::collections::HashMap;
use std::sync::Arc;
use std::sync::RwLock;
```

Source `databend/src/query/common/component/src/fragment.rs:15`

```rs
use std::sync::atomic::AtomicUsize;
use std::sync::atomic::Ordering;

#[derive(Default)]
```

## Verification

**Change impact.** Check the contract in `databend-common-catalog` when changing `databend-common-component`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](74-databend-common-expression-test-support.md)
