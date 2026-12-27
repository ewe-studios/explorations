# databend-functions-scalar-datetime

Calendar values of a timestamp column by integer arithmetic.

Source `databend/src/query/functions/src/scalars/timestamp/Cargo.toml:1`. This page covers `src/query/functions/src/scalars/timestamp` at `7b08e8480d1c`.

## Where the code lives

`src/query/functions/src/scalars/timestamp/src/lib.rs`, `src/query/functions/src/scalars/timestamp/src/datetime.rs`, `src/query/functions/src/scalars/timestamp/src/interval.rs`, `src/query/functions/src/scalars/timestamp/src/date_round.rs`, `src/query/functions/src/scalars/timestamp/src/date_format.rs`, `src/query/functions/src/scalars/timestamp/src/date_extract.rs`.

Selected declarations and module names in source order include `date_arithmetic`, `date_conversion`, `timezone_arg`, `datetime`, `interval`, `register`, `register_casts`, `calc_date_to_timestamp`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/functions/src/scalars/timestamp"] --> N2["Cargo.toml"] --> N3["databend-functions-scalar-datetime"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-column`, `databend-common-exception`, `databend-common-expression`, `databend-common-timezone`.

Other manifests here that declare this name include `databend-common-functions`.

Declared dependencies include `chrono`, `chrono-tz`, `databend-common-base`, `databend-common-column`, `databend-common-exception`, `databend-common-expression`, `databend-common-timezone`, `dtparse`, `num-traits`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-functions"] --> N1["databend-functions-scalar-datetime"] --> N2["chrono"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-column](16-databend-common-column.md) · `dependencies` · `src/common/column`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-timezone](28-databend-common-timezone.md) · `dependencies` · `src/common/timezone`

### Manifests that reference this package

- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/query/functions/src/scalars/timestamp`

## Source coverage

This directory contains 13 tracked paths outside nested package directories. The index found declarations in 12. The following files have the most matches. Counts include fields and test helpers.

- `src/query/functions/src/scalars/timestamp/src/date_extract.rs` · 78 matches
- `src/query/functions/src/scalars/timestamp/src/date_arithmetic.rs` · 68 matches
- `src/query/functions/src/scalars/timestamp/src/date_round.rs` · 61 matches
- `src/query/functions/src/scalars/timestamp/src/datetime.rs` · 53 matches

## Read the implementation

Source `databend/src/query/functions/src/scalars/timestamp/src/lib.rs:26`

```rs
pub mod date_arithmetic;
pub mod date_conversion;
mod date_extract;
mod date_format;
```

Source `databend/src/query/functions/src/scalars/timestamp/src/datetime.rs:15`

```rs
use std::iter::once;
use std::sync::Arc;

use chrono::DateTime;
```

Source `databend/src/query/functions/src/scalars/timestamp/src/lib.rs:30`

```rs
mod date_round;
mod date_time_slice;
mod fixed_offset;
mod timestamp_ntz;
```

## Verification

**Change impact.** Check the contract in `databend-common-functions` when changing `databend-functions-scalar-datetime`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
