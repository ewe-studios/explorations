# databend-functions-scalar-numeric-basic-arithmetic

Registers scalar operations for numeric basic arithmetic. These functions compute values inside expressions. Test null propagation and type conversion before using them in a measure.

Source `databend/src/query/functions/src/scalars/numeric_basic_arithmetic/Cargo.toml:1`. This page covers `src/query/functions/src/scalars/numeric_basic_arithmetic` at `7b08e8480d1c`.

## Where the code lives

`src/query/functions/src/scalars/numeric_basic_arithmetic/src/lib.rs`, `src/query/functions/src/scalars/numeric_basic_arithmetic/src/arithmetic_modulo.rs`, `src/query/functions/src/scalars/numeric_basic_arithmetic/src/numeric_basic_arithmetic.rs`.

Selected declarations and module names in source order include `arithmetic_modulo`, `numeric_basic_arithmetic`, `vectorize_modulo`, `ModuloValue`, `RemScalar`, `register_plus`, `register_minus`, `register_multiply`, `divide_function`, `register_divide`, `div0_function`, `divnull_function`, `register_intdiv`, `register_modulo`, `register_div_arithmetic`, `register_numeric_basic_arithmetic`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/functions/src/scalars/numeric_basic_arithmetic"] --> N2["Cargo.toml"] --> N3["databend-functions-scalar-numeric-basic-arithmetic"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-expression`.

Other manifests here that declare this name include `databend-common-functions`, `databend-functions-scalar-integer-basic-arithmetic`.

Declared dependencies include `databend-common-expression`, `match-template`, `num-traits`, `strength_reduce`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-functions"] --> N1["databend-functions-scalar-numeric-basic-arithmetic"] --> N2["databend-common-expression"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`

### Manifests that reference this package

- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/query/functions/src/scalars/numeric_basic_arithmetic`
- [databend / databend-functions-scalar-integer-basic-arithmetic](99-databend-functions-scalar-integer-basic-arithmetic.md) · `dependencies` · `src/query/functions/src/scalars/numeric_basic_arithmetic`

## Source coverage

This directory contains 4 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `src/query/functions/src/scalars/numeric_basic_arithmetic/src/numeric_basic_arithmetic.rs` · 24 matches
- `src/query/functions/src/scalars/numeric_basic_arithmetic/src/arithmetic_modulo.rs` · 9 matches
- `src/query/functions/src/scalars/numeric_basic_arithmetic/src/lib.rs` · 2 matches

## Read the implementation

Source `databend/src/query/functions/src/scalars/numeric_basic_arithmetic/src/lib.rs:25`

```rs
pub mod arithmetic_modulo;
pub mod numeric_basic_arithmetic;

pub use arithmetic_modulo::vectorize_modulo;
```

Source `databend/src/query/functions/src/scalars/numeric_basic_arithmetic/src/arithmetic_modulo.rs:15`

```rs
use std::ops::Rem;

use databend_common_expression::EvalContext;
use databend_common_expression::Value;
```

Source `databend/src/query/functions/src/scalars/numeric_basic_arithmetic/src/numeric_basic_arithmetic.rs:15`

```rs
use std::ops::Rem;

use databend_common_expression::FunctionDomain;
use databend_common_expression::FunctionRegistry;
```

## Verification

**Change impact.** Check the contract in `databend-common-functions` when changing `databend-functions-scalar-numeric-basic-arithmetic`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](102-databend-functions-scalar-datetime.md)
