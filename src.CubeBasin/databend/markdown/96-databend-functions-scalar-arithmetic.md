# databend-functions-scalar-arithmetic

Registers scalar operations for arithmetic. These functions compute values inside expressions. Test null propagation and type conversion before using them in a measure.

Source `databend/src/query/functions/src/scalars/arithmetic/Cargo.toml:1`. This page covers `src/query/functions/src/scalars/arithmetic` at `7b08e8480d1c`.

## Where the code lives

`src/query/functions/src/scalars/arithmetic/src/lib.rs`, `src/query/functions/src/scalars/arithmetic/src/arithmetic.rs`.

Selected declarations and module names in source order include `arithmetic`, `register`, `register_binary_arithmetic`, `register_unary_arithmetic`, `register_number_to_string`, `register_number_to_number`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/functions/src/scalars/arithmetic"] --> N2["Cargo.toml"] --> N3["databend-functions-scalar-arithmetic"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-expression`, `databend-functions-scalar-decimal`.

Other manifests here that declare this name include `databend-common-functions`.

Declared dependencies include `databend-common-expression`, `databend-functions-scalar-decimal`, `lexical-core`, `match-template`, `num-traits`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-functions"] --> N1["databend-functions-scalar-arithmetic"] --> N2["databend-common-expression"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-functions-scalar-decimal](97-databend-functions-scalar-decimal.md) · `dependencies` · `src/query/functions/src/scalars/decimal`

### Manifests that reference this package

- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/query/functions/src/scalars/arithmetic`

## Source coverage

This directory contains 3 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `src/query/functions/src/scalars/arithmetic/src/arithmetic.rs` · 24 matches
- `src/query/functions/src/scalars/arithmetic/src/lib.rs` · 1 matches

## Read the implementation

Source `databend/src/query/functions/src/scalars/arithmetic/src/lib.rs:23`

```rs
pub mod arithmetic;

pub use arithmetic::*;
```

Source `databend/src/query/functions/src/scalars/arithmetic/src/arithmetic.rs:17`

```rs
use std::ops::BitAnd;
use std::ops::BitOr;
use std::ops::BitXor;
use std::str::FromStr;
```

Source `databend/src/query/functions/src/scalars/arithmetic/src/arithmetic.rs:22`

```rs
use databend_common_expression::FunctionDomain;
use databend_common_expression::FunctionRegistry;
use databend_common_expression::serialize::read_decimal_with_size;
use databend_common_expression::try_vectorize_with_builder_1_arg;
```

## Verification

**Change impact.** Check the contract in `databend-common-functions` when changing `databend-functions-scalar-arithmetic`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](97-databend-functions-scalar-decimal.md)
