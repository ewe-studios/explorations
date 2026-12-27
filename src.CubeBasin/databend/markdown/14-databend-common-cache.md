# databend-common-cache

A cache that holds a limited number of key-value pairs.

Source `databend/src/common/cache/Cargo.toml:1`. This page covers `src/common/cache` at `7b08e8480d1c`.

## Where the code lives

`src/common/cache/src/lib.rs`, `src/common/cache/src/cache.rs`, `src/common/cache/src/ghost.rs`, `src/common/cache/src/s3fifo.rs`, `src/common/cache/src/mem_sized.rs`, `src/common/cache/src/cache/lru.rs`.

Selected declarations and module names in source order include `cache`, `hashbrown`, `mem_sized`, `s3fifo`, `lru`, `Cache`, `S3FifoConfig`, `S3Fifo`, `MemSized`, `LruCache`, `IntoIter`, `Iter`, `IterMut`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/common/cache"] --> N2["Cargo.toml"] --> N3["databend-common-cache"]
```

## Dependency boundary

Other manifests here that declare this name include `databend-query-script-udf-support`, `databend-query`, `databend-storages-common-cache`.

Declared dependencies include `hashbrown`, `hashlink`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-query-script-udf-support"] --> N1["databend-common-cache"] --> N2["hashbrown"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Manifests that reference this package

- [databend / databend-query-script-udf-support](61-databend-query-script-udf-support.md) · `dependencies` · `src/common/cache`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/common/cache`
- [databend / databend-storages-common-cache](89-databend-storages-common-cache.md) · `dependencies` · `src/common/cache`

## Source coverage

This directory contains 13 tracked paths outside nested package directories. The index found declarations in 12. The following files have the most matches. Counts include fields and test helpers.

- `src/common/cache/src/s3fifo.rs` · 86 matches
- `src/common/cache/src/cache/lru.rs` · 54 matches
- `src/common/cache/tests/it/s3fifo.rs` · 25 matches
- `src/common/cache/tests/it/hit_rate.rs` · 21 matches

## Read the implementation

Source `databend/src/common/cache/src/lib.rs:17`

```rs
mod cache;
mod ghost;
mod mem_sized;
mod s3fifo;
```

Source `databend/src/common/cache/src/cache.rs:15`

```rs
pub mod lru;

use std::borrow::Borrow;
use std::hash::Hash;
```

Source `databend/src/common/cache/src/ghost.rs:15`

```rs
use std::collections::VecDeque;

use hashbrown::HashMap;
```

## Verification

Start with `src/common/cache/tests/alloc_failure.rs`, `src/common/cache/tests/it/cache.rs`, `src/common/cache/tests/it/cache/lru.rs`, `src/common/cache/tests/it/hit_rate.rs`.

**Change impact.** Check the contract in `databend-query-script-udf-support` when changing `databend-common-cache`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](15-databend-common-cloud-control.md)
