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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-pipeline](59-databend-common-pipeline.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/storage`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/storages/common/table_meta`

### Manifests that reference this package

- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/common/component`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/common/component`

## Source coverage

This directory contains 9 tracked paths outside nested package directories. The index found declarations in 8. The following files have the most matches. Counts include fields and test helpers.

- `src/query/common/component/src/copy.rs` · 17 matches
- `src/query/common/component/src/broadcast.rs` · 14 matches
- `src/query/common/component/src/result_cache.rs` · 11 matches
- `src/query/common/component/src/mutation.rs` · 7 matches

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
