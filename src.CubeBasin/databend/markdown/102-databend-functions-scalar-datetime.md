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

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](02-databend.md)
