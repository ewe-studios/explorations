# databend-common-sql

Translates query text into plans used by the execution layer.

Source `databend/src/query/sql/Cargo.toml:1`. This page covers `src/query/sql` at `7b08e8480d1c`.

## Where the code lives

`src/query/sql/src/lib.rs`, `src/query/sql/src/planner/plans/ddl/index.rs`, `src/query/sql/src/planner/binder/ddl/index.rs`, `src/query/sql/src/planner/plans/ddl/worker.rs`, `src/query/sql/src/planner/binder/ddl/worker.rs`, `src/query/sql/src/planner/semantic/stored_column/index.rs`.

Selected declarations and module names in source order include `evaluator`, `executor`, `planner`, `CreateTableIndexPlan`, `IndexUserDictionary`, `DropTableIndexPlan`, `RefreshTableIndexPlan`, `super`, `worker_schema`, `CreateWorkerPlan`, `AlterWorkerPlan`, `DropWorkerPlan`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/sql"] --> N2["Cargo.toml"] --> N3["databend-common-sql"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-base`, `databend-common-catalog`, `databend-common-cloud-control`, `databend-common-compress`, `databend-common-config`, `databend-common-exception`, `databend-common-expression`, `databend-common-functions`, `databend-common-io`, `databend-common-license`, `databend-common-management`, `databend-common-meta-api`, `databend-common-meta-app`, `databend-common-metrics`, `databend-common-pipeline`, `databend-common-script`, `databend-common-settings`, `databend-common-statistics`, `databend-common-storage`, `databend-common-storages-basic`, `databend-common-tracing`, `databend-common-users`, `databend-enterprise-features`, `databend-storages-common-cache`, `databend-storages-common-stage`, `databend-storages-common-table-meta`.

Other manifests here that declare this name include `databend-enterprise-query`, `databend-common-pipeline-transforms`, `databend-query-script-udf-support`, `databend-query`, `databend-common-sql-test-support`, `databend-common-storages-fuse`, `databend-common-storages-stream`, `databend-common-storages-system`, `databend-query-task-support`, `databend-planner-replay`.

Declared dependencies include `databend-common-ast`, `databend-common-base`, `databend-common-catalog`, `databend-common-cloud-control`, `databend-common-compress`, `databend-common-config`, `databend-common-exception`, `databend-common-expression`, `databend-common-functions`, `databend-common-io`, `databend-common-license`, `databend-common-management`, `databend-common-meta-api`, `databend-common-meta-app`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-enterprise-query"] --> N1["databend-common-sql"] --> N2["databend-common-ast"]
```

## Read the implementation

Source `databend/src/query/sql/src/lib.rs:36`

```rs
pub mod evaluator;
pub mod executor;
pub mod planner;
```

Source `databend/src/query/sql/src/planner/plans/ddl/index.rs:15`

```rs
use std::collections::BTreeMap;
use std::sync::Arc;

use databend_common_ast::ast::TableIndexType;
```

Source `databend/src/query/sql/src/lib.rs:40`

```rs
pub use planner::*;

/// Convert a meta service error to an ErrorCode.
pub(crate) fn meta_service_error(
```

## Verification

Start with `src/query/sql/src/planner/binder/ddl/index_spec.rs`, `src/query/sql/src/planner/optimizer/mutation_locality_test.rs`, `src/query/sql/tests/it/framework/golden.rs`, `src/query/sql/tests/it/framework/mod.rs`.

**Change impact.** Check the contract in `databend-enterprise-query` when changing `databend-common-sql`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](65-databend-query-storage-stage-support.md)
