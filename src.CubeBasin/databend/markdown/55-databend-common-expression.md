# databend-common-expression

Represents and evaluates typed expressions over input columns.

Source `databend/src/query/expression/Cargo.toml:1`. This page covers `src/query/expression` at `7b08e8480d1c`.

## Where the code lives

`src/query/expression/src/lib.rs`, `src/query/expression/src/hilbert/index.rs`, `src/query/expression/src/block.rs`, `src/query/expression/src/types.rs`, `src/query/expression/src/schema.rs`, `src/query/expression/src/symbol.rs`.

Selected declarations and module names in source order include `aggregate`, `auto_cast_rules`, `cast_plan`, `conversion`, `converts`, `filter`, `geographic`, `hash_util`, `row_encoding`, `sampler`, `schema`, `type_check`, `types`, `utils`, `values`, `expr`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/expression"] --> N2["Cargo.toml"] --> N3["databend-common-expression"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-base`, `databend-common-column`, `databend-common-datavalues`, `databend-common-exception`, `databend-common-frozen-api`, `databend-common-grpc`, `databend-common-hashtable`, `databend-common-io`, `databend-common-metrics`, `databend-common-statistics`, `databend-common-timezone`.

Other manifests here that declare this name include `databend-common-storage`, `databend-common-meta-api`, `databend-common-meta-app`, `databend-meta-binaries`, `databend-common-proto-conv`, `databend-common-meta-schema-api-test-suite`, `databend-common-catalog`, `databend-codegen`, `databend-common-component`, `databend-enterprise-query`, `databend-common-expression-test-support`, `databend-common-formats`, `databend-common-functions`, `databend-functions-scalar-arithmetic`, `databend-functions-scalar-decimal`, `databend-functions-scalar-geo`, `databend-functions-scalar-integer-basic-arithmetic`, `databend-functions-scalar-math`, `databend-functions-scalar-numeric-basic-arithmetic`, `databend-functions-scalar-datetime`, `databend-common-pipeline`, `databend-common-pipeline-transforms`, `databend-query-script-udf-support`, `databend-query`, `databend-common-sql`, `databend-common-sql-test-support`, `databend-common-storages-basic`, `databend-storages-common-blocks`, `databend-storages-common-cache`, `databend-storages-common-index`, `databend-storages-common-io`, `databend-storages-common-pruner`, `databend-storages-common-stage`, `databend-storages-common-table-meta`, `databend-common-storages-fuse`, `databend-common-storages-iceberg`, `databend-common-storages-orc`, `databend-common-storages-paimon`, `databend-common-storages-parquet`, `databend-common-storages-stage`, `databend-common-storages-stream`, `databend-common-storages-system`, `databend-query-task-support`.

Declared dependencies include `ahash`, `arrow-array`, `arrow-buffer`, `arrow-cast`, `arrow-data`, `arrow-flight`, `arrow-ipc`, `arrow-schema`, `arrow-select`, `async-backtrace`, `base64`, `borsh`, `bumpalo`, `chrono`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-storage"] --> N1["databend-common-expression"] --> N2["ahash"]
```

## Read the implementation

Source `databend/src/query/expression/src/lib.rs:40`

```rs
mod block;

pub mod aggregate;
pub mod auto_cast_rules;
```

Source `databend/src/query/expression/src/lib.rs:44`

```rs
mod block_vec;
pub mod cast_plan;
mod constant_folder;
mod context_deps;
```

Source `databend/src/query/expression/src/lib.rs:48`

```rs
pub mod conversion;
pub mod converts;
mod evaluator;
mod expression;
```

## Verification

Start with `src/query/expression/src/stored_value_eq_test.rs`, `src/query/expression/tests/it/aggregate.rs`, `src/query/expression/tests/it/aggregate_group_keys.rs`, `src/query/expression/tests/it/arrow.rs`.

**Change impact.** Check the contract in `databend-common-storage` when changing `databend-common-expression`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](56-databend-common-formats.md)
