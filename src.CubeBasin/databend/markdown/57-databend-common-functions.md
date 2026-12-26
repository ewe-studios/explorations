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
