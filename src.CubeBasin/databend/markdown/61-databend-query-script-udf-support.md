# databend-query-script-udf-support

Script UDF support integrations for Databend query

Source `databend/src/query/script_udf_support/Cargo.toml:1`. This page covers `src/query/script_udf_support` at `7b08e8480d1c`.

## Where the code lives

`src/query/script_udf_support/src/lib.rs`, `src/query/script_udf_support/src/udaf_script.rs`, `src/query/script_udf_support/src/runtime_pool.rs`, `src/query/script_udf_support/src/python_egress.rs`, `src/query/script_udf_support/src/python_worker.rs`, `src/query/script_udf_support/src/udaf_script_stub.rs`.

Selected declarations and module names in source order include `python_egress`, `ScriptUdfFunctionDesc`, `script_udf`, `script_udf_stub`, `AggregateUdfScript`, `UdfAggState`, `create_udaf_script_function`, `RuntimeBuilder`, `Pool`, `python_udf_network_proxy`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/script_udf_support"] --> N2["Cargo.toml"] --> N3["databend-query-script-udf-support"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-cache`, `databend-common-config`, `databend-common-exception`, `databend-common-expression`, `databend-common-grpc`, `databend-common-meta-app`, `databend-common-pipeline-transforms`, `databend-common-sql`, `databend-common-storage`, `databend-common-users`.

Other manifests here that declare this name include `databend-query`.

Declared dependencies include `anyhow`, `arrow-array`, `arrow-cast`, `arrow-ipc`, `arrow-schema`, `arrow-select`, `arrow-udf-python-worker`, `arrow-udf-runtime`, `async-trait`, `bytes`, `databend-common-base`, `databend-common-cache`, `databend-common-config`, `databend-common-exception`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-query"] --> N1["databend-query-script-udf-support"] --> N2["anyhow"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-base](12-databend-common-base.md) · `dev-dependencies` · `src/common/base`
- [databend / databend-common-cache](14-databend-common-cache.md) · `dependencies` · `src/common/cache`
- [databend / databend-common-config](51-databend-common-config.md) · `dependencies` · `src/query/config`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-grpc](20-databend-common-grpc.md) · `dependencies` · `src/common/grpc`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-pipeline-transforms](75-databend-common-pipeline-transforms.md) · `dependencies` · `src/query/pipeline/transforms`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/sql`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/query/users`
- [databend / databend-common-version](31-databend-common-version.md) · `dev-dependencies` · `src/common/version`

### Manifests that reference this package

- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/script_udf_support`

## Source coverage

This directory contains 18 tracked paths outside nested package directories. The index found declarations in 15. The following files have the most matches. Counts include fields and test helpers.

- `src/query/script_udf_support/src/python_worker.rs` · 76 matches
- `src/query/script_udf_support/src/udaf_script.rs` · 66 matches
- `src/query/script_udf_support/src/transform_udf_script.rs` · 49 matches
- `src/query/script_udf_support/src/python_worker_pool.rs` · 34 matches

## Read the implementation

Source `databend/src/query/script_udf_support/src/lib.rs:20`

```rs
mod python_egress;
#[cfg(feature = "python-udf")]
pub use python_egress::python_udf_network_proxy;
```

Source `databend/src/query/script_udf_support/src/udaf_script.rs:15`

```rs
use std::alloc::Layout;
#[cfg(feature = "python-udf")]
use std::collections::HashMap;
use std::fmt;
```

Source `databend/src/query/script_udf_support/src/lib.rs:25`

```rs
mod script_udf {
    #[cfg(feature = "python-udf")]
    pub mod python_worker {
        include!("python_worker.rs");
```

## Verification

Start with `src/query/script_udf_support/src/tests/python_venv.rs`, `src/query/script_udf_support/tests/it/main.rs`, `src/query/script_udf_support/tests/it/python_egress.rs`, `src/query/script_udf_support/tests/python_worker_process.rs`.

**Change impact.** Check the contract in `databend-query` when changing `databend-query-script-udf-support`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](62-databend-query.md)
