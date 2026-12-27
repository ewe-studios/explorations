# databend-common-functions

The casts that the functions of this crate implement.

Source `databend/src/query/functions/Cargo.toml:1`. This page covers `src/query/functions` at `7b08e8480d1c`.

## Where the code lives

`src/query/functions/src/lib.rs`, `src/query/functions/src/casts.rs`, `src/query/functions/src/local.rs`, `src/query/functions/src/cast_rules.rs`, `src/query/functions/src/topk_count.rs`, `src/query/functions/src/srfs/mod.rs`.

Selected declarations and module names in source order include `aggregates`, `local`, `scalars`, `srfs`, `topk_count`, `is_builtin_function`, `is_cacheable_function`, `register`, `inventory`, `LocalFunction`, `LocalFunctionRef`, `resolve_local_functions`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/functions"] --> N2["Cargo.toml"] --> N3["databend-common-functions"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-base`, `databend-common-column`, `databend-common-exception`, `databend-common-expression`, `databend-common-hashtable`, `databend-common-io`, `databend-common-statistics`, `databend-common-timezone`, `databend-common-vector`, `databend-functions-scalar-arithmetic`, `databend-functions-scalar-datetime`, `databend-functions-scalar-decimal`, `databend-functions-scalar-geo`, `databend-functions-scalar-integer-basic-arithmetic`, `databend-functions-scalar-math`, `databend-functions-scalar-numeric-basic-arithmetic`.

Other manifests here that declare this name include `databend-common-management`, `databend-common-pipeline-transforms`, `databend-query`, `databend-common-sql`, `databend-storages-common-index`, `databend-storages-common-pruner`, `databend-storages-common-stage`, `databend-common-storages-fuse`, `databend-common-storages-orc`, `databend-common-storages-parquet`, `databend-common-storages-stage`, `databend-common-storages-system`, `databend-query-task-support`.

Declared dependencies include `ahash`, `argminmax`, `base64`, `blake3`, `borsh`, `bstr`, `bumpalo`, `chrono-tz`, `ctor`, `databend-common-ast`, `databend-common-base`, `databend-common-column`, `databend-common-exception`, `databend-common-expression`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-management"] --> N1["databend-common-functions"] --> N2["ahash"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-column](16-databend-common-column.md) · `dependencies` · `src/common/column`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression-test-support](74-databend-common-expression-test-support.md) · `dev-dependencies` · `src/query/expression/test-support`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-hashtable](21-databend-common-hashtable.md) · `dependencies` · `src/common/hashtable`
- [databend / databend-common-io](23-databend-common-io.md) · `dependencies` · `src/common/io`
- [databend / databend-common-statistics](26-databend-common-statistics.md) · `dependencies` · `src/common/statistics`
- [databend / databend-common-timezone](28-databend-common-timezone.md) · `dependencies` · `src/common/timezone`
- [databend / databend-common-vector](30-databend-common-vector.md) · `dependencies` · `src/common/vector`
- [databend / databend-functions-scalar-arithmetic](96-databend-functions-scalar-arithmetic.md) · `dependencies` · `src/query/functions/src/scalars/arithmetic`
- [databend / databend-functions-scalar-datetime](102-databend-functions-scalar-datetime.md) · `dependencies` · `src/query/functions/src/scalars/timestamp`
- [databend / databend-functions-scalar-decimal](97-databend-functions-scalar-decimal.md) · `dependencies` · `src/query/functions/src/scalars/decimal`
- [databend / databend-functions-scalar-geo](98-databend-functions-scalar-geo.md) · `dependencies` · `src/query/functions/src/scalars/geographic`
- [databend / databend-functions-scalar-integer-basic-arithmetic](99-databend-functions-scalar-integer-basic-arithmetic.md) · `dependencies` · `src/query/functions/src/scalars/integer_arithmetic`
- [databend / databend-functions-scalar-math](100-databend-functions-scalar-math.md) · `dependencies` · `src/query/functions/src/scalars/mathematics`
- [databend / databend-functions-scalar-numeric-basic-arithmetic](101-databend-functions-scalar-numeric-basic-arithmetic.md) · `dependencies` · `src/query/functions/src/scalars/numeric_basic_arithmetic`

### Manifests that reference this package

- [databend / databend-common-expression](55-databend-common-expression.md) · `dev-dependencies` · `src/query/functions`
- [databend / databend-common-management](58-databend-common-management.md) · `dependencies` · `src/query/functions`
- [databend / databend-common-pipeline-transforms](75-databend-common-pipeline-transforms.md) · `dependencies` · `src/query/functions`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/functions`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/query/functions`
- [databend / databend-common-storages-orc](82-databend-common-storages-orc.md) · `dependencies` · `src/query/functions`
- [databend / databend-common-storages-parquet](84-databend-common-storages-parquet.md) · `dependencies` · `src/query/functions`
- [databend / databend-common-storages-stage](85-databend-common-storages-stage.md) · `dependencies` · `src/query/functions`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/query/functions`
- [databend / databend-query-task-support](66-databend-query-task-support.md) · `dependencies` · `src/query/functions`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/functions`
- [databend / databend-storages-common-index](90-databend-storages-common-index.md) · `dependencies` · `src/query/functions`
- [databend / databend-storages-common-pruner](92-databend-storages-common-pruner.md) · `dependencies` · `src/query/functions`
- [databend / databend-storages-common-stage](94-databend-storages-common-stage.md) · `dependencies` · `src/query/functions`

## Source coverage

This directory contains 311 tracked paths outside nested package directories. The index found declarations in 171. The following files have the most matches. Counts include fields and test helpers.

- `src/query/functions/src/scalars/comparison.rs` · 124 matches
- `src/query/functions/src/aggregates/function_impl/adaptors/name_route.rs` · 114 matches
- `src/query/functions/src/aggregates/function_impl/bitmap.rs` · 112 matches
- `src/query/functions/src/aggregates/function_impl/uniq.rs` · 87 matches

## Read the implementation

Source `databend/src/query/functions/src/lib.rs:18`

```rs
use ctor::ctor;
use databend_common_expression::FunctionRegistry;
use databend_common_expression::types::DataType;
use databend_common_expression::types::NumberDataType;
```

Source `databend/src/query/functions/src/lib.rs:22`

```rs
use unicase::Ascii;

use crate::aggregates::registry::AGGR_REGISTRY;
```

Source `databend/src/query/functions/src/lib.rs:26`

```rs
pub mod aggregates;
mod cast_rules;
mod casts;
pub mod local;
```

## Verification

Start with `src/query/functions/tests/it/aggregates/agg_encoded.rs`, `src/query/functions/tests/it/aggregates/agg_hashtable.rs`, `src/query/functions/tests/it/aggregates/aggregate_distinct.rs`, `src/query/functions/tests/it/aggregates/aggregate_if.rs`.

**Change impact.** Check the contract in `databend-common-management` when changing `databend-common-functions`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](58-databend-common-management.md)
