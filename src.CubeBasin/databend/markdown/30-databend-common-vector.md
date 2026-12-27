# databend-common-vector

Provides shared vector operations and representations.

Source `databend/src/common/vector/Cargo.toml:1`. This page covers `src/common/vector` at `7b08e8480d1c`.

## Where the code lives

`src/common/vector/src/lib.rs`, `src/common/vector/src/distance.rs`.

Selected declarations and module names in source order include `distance`, `cosine_distance`, `angular_distance`, `l1_distance`, `l2_distance`, `inner_product`, `cosine_distance_64`, `l1_distance_64`, `l2_distance_64`, `inner_product_64`, `vector_norm`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/common/vector"] --> N2["Cargo.toml"] --> N3["databend-common-vector"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-exception`.

Other manifests here that declare this name include `databend-common-functions`, `databend-storages-common-index`, `databend-storages-common-table-meta`.

Declared dependencies include `databend-common-exception`, `ndarray`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-functions"] --> N1["databend-common-vector"] --> N2["databend-common-exception"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`

### Manifests that reference this package

- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/common/vector`
- [databend / databend-storages-common-index](90-databend-storages-common-index.md) · `dependencies` · `src/common/vector`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/common/vector`

## Source coverage

This directory contains 5 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `src/common/vector/src/distance.rs` · 10 matches
- `src/common/vector/tests/it/main.rs` · 1 matches
- `src/common/vector/tests/it/distance.rs` · 1 matches
- `src/common/vector/src/lib.rs` · 1 matches

## Read the implementation

Source `databend/src/common/vector/src/lib.rs:15`

```rs
mod distance;

pub use distance::angular_distance;
pub use distance::cosine_distance;
```

Source `databend/src/common/vector/src/distance.rs:15`

```rs
use databend_common_exception::ErrorCode;
use databend_common_exception::Result;
use ndarray::ArrayView;
```

Source `databend/src/common/vector/src/lib.rs:19`

```rs
pub use distance::cosine_distance_64;
pub use distance::inner_product;
pub use distance::inner_product_64;
pub use distance::l1_distance;
```

## Verification

Start with `src/common/vector/tests/it/distance.rs`, `src/common/vector/tests/it/main.rs`.

**Change impact.** Check the contract in `databend-common-functions` when changing `databend-common-vector`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](31-databend-common-version.md)
