# databend-functions-scalar-integer-basic-arithmetic

Registers scalar operations for integer basic arithmetic. These functions compute values inside expressions. Test null propagation and type conversion before using them in a measure.

Source `databend/src/query/functions/src/scalars/integer_arithmetic/Cargo.toml:1`. This page covers `src/query/functions/src/scalars/integer_arithmetic` at `7b08e8480d1c`.

## Where the code lives

`src/query/functions/src/scalars/integer_arithmetic/src/lib.rs`, `src/query/functions/src/scalars/integer_arithmetic/src/integer_arithmetic.rs`.

Selected declarations and module names in source order include `integer_arithmetic`, `register_integer_basic_arithmetic`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/functions/src/scalars/integer_arithmetic"] --> N2["Cargo.toml"] --> N3["databend-functions-scalar-integer-basic-arithmetic"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-expression`, `databend-functions-scalar-numeric-basic-arithmetic`.

Other manifests here that declare this name include `databend-common-functions`.

Declared dependencies include `databend-common-expression`, `databend-functions-scalar-numeric-basic-arithmetic`, `match-template`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-functions"] --> N1["databend-functions-scalar-integer-basic-arithmetic"] --> N2["databend-common-expression"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-functions-scalar-numeric-basic-arithmetic](101-databend-functions-scalar-numeric-basic-arithmetic.md) · `dependencies` · `src/query/functions/src/scalars/numeric_basic_arithmetic`

### Manifests that reference this package

- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/query/functions/src/scalars/integer_arithmetic`

## Source coverage

This directory contains 3 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `src/query/functions/src/scalars/integer_arithmetic/src/lib.rs` · 1 matches
- `src/query/functions/src/scalars/integer_arithmetic/src/integer_arithmetic.rs` · 1 matches

## Read the implementation

Source `databend/src/query/functions/src/scalars/integer_arithmetic/src/lib.rs:23`

```rs
pub mod integer_arithmetic;

pub use integer_arithmetic::*;
```

Source `databend/src/query/functions/src/scalars/integer_arithmetic/src/integer_arithmetic.rs:15`

```rs
use databend_common_expression::FunctionRegistry;
use databend_common_expression::types::ALL_INTEGER_TYPES;
use databend_common_expression::types::NumberDataType;
use databend_common_expression::with_integer_mapped_type;
```

Source `databend/src/query/functions/src/scalars/integer_arithmetic/src/integer_arithmetic.rs:19`

```rs
use databend_functions_scalar_numeric_basic_arithmetic::numeric_basic_arithmetic::register_divide;
use databend_functions_scalar_numeric_basic_arithmetic::numeric_basic_arithmetic::register_intdiv;
use databend_functions_scalar_numeric_basic_arithmetic::numeric_basic_arithmetic::register_minus;
use databend_functions_scalar_numeric_basic_arithmetic::numeric_basic_arithmetic::register_modulo;
```

## Verification

**Change impact.** Check the contract in `databend-common-functions` when changing `databend-functions-scalar-integer-basic-arithmetic`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](100-databend-functions-scalar-math.md)
