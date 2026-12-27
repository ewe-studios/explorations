# databend-functions-scalar-geo

Registers scalar operations for geo. These functions compute values inside expressions. Test null propagation and type conversion before using them in a measure.

Source `databend/src/query/functions/src/scalars/geographic/Cargo.toml:1`. This page covers `src/query/functions/src/scalars/geographic` at `7b08e8480d1c`.

## Where the code lives

`src/query/functions/src/scalars/geographic/src/lib.rs`, `src/query/functions/src/scalars/geographic/src/geo.rs`, `src/query/functions/src/scalars/geographic/src/geo_h3.rs`, `src/query/functions/src/scalars/geographic/src/geometry.rs`, `src/query/functions/src/scalars/geographic/src/register.rs`, `src/query/functions/src/scalars/geographic/src/geography.rs`.

Selected declarations and module names in source order include `geo`, `geo_h3`, `geography`, `geometry`, `register`, `geo_dist_init`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/functions/src/scalars/geographic"] --> N2["Cargo.toml"] --> N3["databend-functions-scalar-geo"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-exception`, `databend-common-expression`, `databend-common-io`.

Other manifests here that declare this name include `databend-common-functions`.

Declared dependencies include `databend-common-exception`, `databend-common-expression`, `databend-common-io`, `geo`, `geohash`, `geozero`, `h3o`, `hex`, `jsonb`, `num-traits`, `proj4rs`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-functions"] --> N1["databend-functions-scalar-geo"] --> N2["databend-common-exception"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-io](23-databend-common-io.md) · `dependencies` · `src/common/io`

### Manifests that reference this package

- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/query/functions/src/scalars/geographic`

## Source coverage

This directory contains 7 tracked paths outside nested package directories. The index found declarations in 6. The following files have the most matches. Counts include fields and test helpers.

- `src/query/functions/src/scalars/geographic/src/geo.rs` · 36 matches
- `src/query/functions/src/scalars/geographic/src/register.rs` · 12 matches
- `src/query/functions/src/scalars/geographic/src/lib.rs` · 5 matches
- `src/query/functions/src/scalars/geographic/src/geometry.rs` · 4 matches

## Read the implementation

Source `databend/src/query/functions/src/scalars/geographic/src/lib.rs:25`

```rs
pub mod geo;
pub mod geo_h3;
pub mod geography;
pub mod geometry;
```

Source `databend/src/query/functions/src/scalars/geographic/src/geo.rs:15`

```rs
use std::mem::MaybeUninit;
use std::num::Wrapping;
use std::sync::Arc;
use std::sync::Once;
```

Source `databend/src/query/functions/src/scalars/geographic/src/geo.rs:19`

```rs
use std::sync::OnceLock;

use databend_common_expression::Column;
use databend_common_expression::EvalContext;
```

## Verification

**Change impact.** Check the contract in `databend-common-functions` when changing `databend-functions-scalar-geo`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](99-databend-functions-scalar-integer-basic-arithmetic.md)
