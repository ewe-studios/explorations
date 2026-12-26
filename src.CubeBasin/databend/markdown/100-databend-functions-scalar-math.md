# databend-functions-scalar-math

Registers scalar operations for math. These functions compute values inside expressions. Test null propagation and type conversion before using them in a measure.

Source `databend/src/query/functions/src/scalars/mathematics/Cargo.toml:1`. This page covers `src/query/functions/src/scalars/mathematics` at `7b08e8480d1c`.

## Where the code lives

`src/query/functions/src/scalars/mathematics/src/lib.rs`, `src/query/functions/src/scalars/mathematics/src/math.rs`.

Selected declarations and module names in source order include `math`, `register`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/functions/src/scalars/mathematics"] --> N2["Cargo.toml"] --> N3["databend-functions-scalar-math"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-expression`, `databend-functions-scalar-decimal`.

Other manifests here that declare this name include `databend-common-functions`.

Declared dependencies include `crc32fast`, `databend-common-base`, `databend-common-expression`, `databend-functions-scalar-decimal`, `match-template`, `num-traits`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-functions"] --> N1["databend-functions-scalar-math"] --> N2["crc32fast"]
```

## Read the implementation

Source `databend/src/query/functions/src/scalars/mathematics/src/math.rs:15`

```rs
use std::cmp::Ordering;
use std::f64::consts::E;
use std::f64::consts::PI;
use std::fmt;
```

Source `databend/src/query/functions/src/scalars/mathematics/src/math.rs:19`

```rs
use std::marker::PhantomData;

use databend_common_base::base::OrderedFloat;
use databend_common_expression::FunctionDomain;
```

Source `databend/src/query/functions/src/scalars/mathematics/src/math.rs:23`

```rs
use databend_common_expression::FunctionRegistry;
use databend_common_expression::Value;
use databend_common_expression::function_stat::ReturnStat;
use databend_common_expression::stat_distribution::NdvEstimate;
```

## Verification

**Change impact.** Check the contract in `databend-common-functions` when changing `databend-functions-scalar-math`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](101-databend-functions-scalar-numeric-basic-arithmetic.md)
