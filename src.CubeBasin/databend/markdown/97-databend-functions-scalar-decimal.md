# databend-functions-scalar-decimal

Registers scalar operations for decimal. These functions compute values inside expressions. Test null propagation and type conversion before using them in a measure.

Source `databend/src/query/functions/src/scalars/decimal/Cargo.toml:1`. This page covers `src/query/functions/src/scalars/decimal` at `7b08e8480d1c`.

## Where the code lives

`src/query/functions/src/scalars/decimal/src/lib.rs`, `src/query/functions/src/scalars/decimal/src/cast.rs`, `src/query/functions/src/scalars/decimal/src/hash.rs`, `src/query/functions/src/scalars/decimal/src/math.rs`, `src/query/functions/src/scalars/decimal/src/uuid.rs`, `src/query/functions/src/scalars/decimal/src/decimal.rs`.

Selected declarations and module names in source order include `arithmetic`, `cast`, `comparison`, `hash`, `math`, `uuid`, `register_to_decimal`, `register_decimal_to_float`, `register_decimal_to_int`, `register_decimal_to_string`, `convert_to_decimal`, `other_to_decimal`, `convert_to_decimal_domain`, `decimal_to_decimal`, `strict_decimal_data_type`, `register_decimal_casts`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/functions/src/scalars/decimal"] --> N2["Cargo.toml"] --> N3["databend-functions-scalar-decimal"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-expression`.

Other manifests here that declare this name include `databend-common-functions`, `databend-functions-scalar-arithmetic`, `databend-functions-scalar-math`.

Declared dependencies include `databend-common-base`, `databend-common-expression`, `jsonb`, `match-template`, `num-bigint`, `num-traits`, `uuid`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-functions"] --> N1["databend-functions-scalar-decimal"] --> N2["databend-common-base"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`

### Manifests that reference this package

- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/query/functions/src/scalars/decimal`
- [databend / databend-functions-scalar-arithmetic](96-databend-functions-scalar-arithmetic.md) · `dependencies` · `src/query/functions/src/scalars/decimal`
- [databend / databend-functions-scalar-math](100-databend-functions-scalar-math.md) · `dependencies` · `src/query/functions/src/scalars/decimal`

## Source coverage

This directory contains 17 tracked paths outside nested package directories. The index found declarations in 16. The following files have the most matches. Counts include fields and test helpers.

- `src/query/functions/src/scalars/decimal/src/arithmetic/kernel.rs` · 100 matches
- `src/query/functions/src/scalars/decimal/src/arithmetic/row.rs` · 83 matches
- `src/query/functions/src/scalars/decimal/src/decimal.rs` · 56 matches
- `src/query/functions/src/scalars/decimal/src/arithmetic/plan.rs` · 50 matches

## Read the implementation

Source `databend/src/query/functions/src/scalars/decimal/src/lib.rs:25`

```rs
mod arithmetic;
mod cast;
mod cast_from_jsonb;
mod comparison;
```

Source `databend/src/query/functions/src/scalars/decimal/src/cast.rs:15`

```rs
use std::borrow::Cow;
use std::cmp::Ordering;
use std::sync::Arc;
```

Source `databend/src/query/functions/src/scalars/decimal/src/lib.rs:29`

```rs
mod decimal;
mod hash;
mod math;
mod uuid;
```

## Verification

**Change impact.** Check the contract in `databend-common-functions` when changing `databend-functions-scalar-decimal`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](98-databend-functions-scalar-geo.md)
