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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-column](16-databend-common-column.md) · `dependencies` · `src/common/column`
- [databend / databend-common-datavalues](52-databend-common-datavalues.md) · `dependencies` · `src/query/datavalues`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression-test-support](74-databend-common-expression-test-support.md) · `dev-dependencies` · `src/query/expression/test-support`
- [databend / databend-common-frozen-api](19-databend-common-frozen-api.md) · `dependencies` · `src/common/frozen_api`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dev-dependencies` · `src/query/functions`
- [databend / databend-common-grpc](20-databend-common-grpc.md) · `dependencies` · `src/common/grpc`
- [databend / databend-common-hashtable](21-databend-common-hashtable.md) · `dependencies` · `src/common/hashtable`
- [databend / databend-common-io](23-databend-common-io.md) · `dependencies` · `src/common/io`
- [databend / databend-common-metrics](25-databend-common-metrics.md) · `dependencies` · `src/common/metrics`
- [databend / databend-common-statistics](26-databend-common-statistics.md) · `dependencies` · `src/common/statistics`
- [databend / databend-common-timezone](28-databend-common-timezone.md) · `dependencies` · `src/common/timezone`

### Manifests that reference this package

- [databend / databend-codegen](50-databend-codegen.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-component](73-databend-common-component.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-expression-test-support](74-databend-common-expression-test-support.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-formats](56-databend-common-formats.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-management](58-databend-common-management.md) · `dev-dependencies` · `src/query/expression`
- [databend / databend-common-meta-api](33-databend-common-meta-api.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-meta-schema-api-test-suite](44-databend-common-meta-schema-api-test-suite.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-pipeline-transforms](75-databend-common-pipeline-transforms.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-pipeline](59-databend-common-pipeline.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-proto-conv](41-databend-common-proto-conv.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-sql-test-support](76-databend-common-sql-test-support.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-storages-basic](77-databend-common-storages-basic.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-storages-iceberg](80-databend-common-storages-iceberg.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-storages-orc](82-databend-common-storages-orc.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-storages-paimon](83-databend-common-storages-paimon.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-storages-parquet](84-databend-common-storages-parquet.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-storages-stage](85-databend-common-storages-stage.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-storages-stream](86-databend-common-storages-stream.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-users](67-databend-common-users.md) · `dev-dependencies` · `src/query/expression`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/query/expression`
- [databend / databend-functions-scalar-arithmetic](96-databend-functions-scalar-arithmetic.md) · `dependencies` · `src/query/expression`
- [databend / databend-functions-scalar-datetime](102-databend-functions-scalar-datetime.md) · `dependencies` · `src/query/expression`
- [databend / databend-functions-scalar-decimal](97-databend-functions-scalar-decimal.md) · `dependencies` · `src/query/expression`
- [databend / databend-functions-scalar-geo](98-databend-functions-scalar-geo.md) · `dependencies` · `src/query/expression`
- [databend / databend-functions-scalar-integer-basic-arithmetic](99-databend-functions-scalar-integer-basic-arithmetic.md) · `dependencies` · `src/query/expression`
- [databend / databend-functions-scalar-math](100-databend-functions-scalar-math.md) · `dependencies` · `src/query/expression`
- [databend / databend-functions-scalar-numeric-basic-arithmetic](101-databend-functions-scalar-numeric-basic-arithmetic.md) · `dependencies` · `src/query/expression`
- [databend / databend-meta-binaries](36-databend-meta-binaries.md) · `dependencies` · `src/query/expression`
- [databend / databend-query-script-udf-support](61-databend-query-script-udf-support.md) · `dependencies` · `src/query/expression`
- [databend / databend-query-task-support](66-databend-query-task-support.md) · `dependencies` · `src/query/expression`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/expression`
- [databend / databend-storages-common-blocks](88-databend-storages-common-blocks.md) · `dependencies` · `src/query/expression`
- [databend / databend-storages-common-cache](89-databend-storages-common-cache.md) · `dependencies` · `src/query/expression`
- [databend / databend-storages-common-index](90-databend-storages-common-index.md) · `dependencies` · `src/query/expression`
- [databend / databend-storages-common-io](91-databend-storages-common-io.md) · `dependencies` · `src/query/expression`
- [databend / databend-storages-common-pruner](92-databend-storages-common-pruner.md) · `dependencies` · `src/query/expression`
- [databend / databend-storages-common-stage](94-databend-storages-common-stage.md) · `dependencies` · `src/query/expression`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/expression`

## Source coverage

This directory contains 200 tracked paths outside nested package directories. The index found declarations in 195. The following files have the most matches. Counts include fields and test helpers.

- `src/query/expression/src/utils/arithmetics_type.rs` · 584 matches
- `src/query/expression/src/types/decimal.rs` · 472 matches
- `src/query/expression/src/types/number.rs` · 376 matches
- `src/query/expression/src/aggregate/aggregate_function.rs` · 292 matches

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
