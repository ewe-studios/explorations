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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-cloud-control](15-databend-common-cloud-control.md) · `dependencies` · `src/common/cloud_control`
- [databend / databend-common-compress](17-databend-common-compress.md) · `dependencies` · `src/common/compress`
- [databend / databend-common-config](51-databend-common-config.md) · `dependencies` · `src/query/config`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression-test-support](74-databend-common-expression-test-support.md) · `dev-dependencies` · `src/query/expression/test-support`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/query/functions`
- [databend / databend-common-io](23-databend-common-io.md) · `dependencies` · `src/common/io`
- [databend / databend-common-license](24-databend-common-license.md) · `dependencies` · `src/common/license`
- [databend / databend-common-management](58-databend-common-management.md) · `dependencies` · `src/query/management`
- [databend / databend-common-meta-api](33-databend-common-meta-api.md) · `dependencies` · `src/meta/api`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-metrics](25-databend-common-metrics.md) · `dependencies` · `src/common/metrics`
- [databend / databend-common-pipeline](59-databend-common-pipeline.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-script](60-databend-common-script.md) · `dependencies` · `src/query/script`
- [databend / databend-common-settings](63-databend-common-settings.md) · `dependencies` · `src/query/settings`
- [databend / databend-common-sql-test-support](76-databend-common-sql-test-support.md) · `dev-dependencies` · `src/query/sql/test-support`
- [databend / databend-common-statistics](26-databend-common-statistics.md) · `dependencies` · `src/common/statistics`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-storages-basic](77-databend-common-storages-basic.md) · `dependencies` · `src/query/storages/basic`
- [databend / databend-common-tracing](29-databend-common-tracing.md) · `dependencies` · `src/common/tracing`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/query/users`
- [databend / databend-enterprise-features](54-databend-enterprise-features.md) · `dependencies` · `src/query/ee_features`
- [databend / databend-storages-common-cache](89-databend-storages-common-cache.md) · `dependencies` · `src/query/storages/common/cache`
- [databend / databend-storages-common-stage](94-databend-storages-common-stage.md) · `dependencies` · `src/query/storages/common/stage`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/storages/common/table_meta`

### Manifests that reference this package

- [databend / databend-common-pipeline-transforms](75-databend-common-pipeline-transforms.md) · `dependencies` · `src/query/sql`
- [databend / databend-common-sql-test-support](76-databend-common-sql-test-support.md) · `dependencies` · `src/query/sql`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/query/sql`
- [databend / databend-common-storages-stream](86-databend-common-storages-stream.md) · `dependencies` · `src/query/sql`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/query/sql`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/query/sql`
- [databend / databend-planner-replay](68-databend-planner-replay.md) · `dependencies` · `src/query/sql`
- [databend / databend-query-script-udf-support](61-databend-query-script-udf-support.md) · `dependencies` · `src/query/sql`
- [databend / databend-query-task-support](66-databend-query-task-support.md) · `dependencies` · `src/query/sql`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/sql`

## Source coverage

This directory contains 662 tracked paths outside nested package directories. The index found declarations in 541. The following files have the most matches. Counts include fields and test helpers.

- `src/query/sql/src/planner/plans/scalar_expr.rs` · 322 matches
- `src/query/sql/src/planner/plans/ddl/table.rs` · 270 matches
- `src/query/sql/src/planner/plans/plan.rs` · 233 matches
- `src/query/sql/src/planner/binder/bind_context.rs` · 207 matches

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
