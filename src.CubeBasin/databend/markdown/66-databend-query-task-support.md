# databend-query-task-support

Task support integrations for Databend query

Source `databend/src/query/task_support/Cargo.toml:1`. This page covers `src/query/task_support` at `7b08e8480d1c`.

## Where the code lives

`src/query/task_support/src/lib.rs`, `src/query/task_support/src/context.rs`, `src/query/task_support/src/interpreters_impl.rs`, `src/query/task_support/src/system_tables/mod.rs`, `src/query/task_support/src/system_tables/tasks.rs`, `src/query/task_support/src/table_functions/mod.rs`.

Selected declarations and module names in source order include `system_tables`, `table_functions`, `context`, `interpreters_impl`, `TaskContext`, `TaskInterpreterManager`, `TaskInterpreter`, `private_task_history`, `private_tasks`, `task_history`, `tasks`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/task_support"] --> N2["Cargo.toml"] --> N3["databend-query-task-support"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-catalog`, `databend-common-cloud-control`, `databend-common-config`, `databend-common-exception`, `databend-common-expression`, `databend-common-functions`, `databend-common-license`, `databend-common-management`, `databend-common-meta-app`, `databend-common-pipeline`, `databend-common-settings`, `databend-common-sql`, `databend-common-storages-basic`, `databend-common-storages-factory`, `databend-common-storages-system`, `databend-common-users`.

Other manifests here that declare this name include `databend-query`.

Declared dependencies include `async-backtrace`, `async-trait`, `chrono`, `databend-common-ast`, `databend-common-catalog`, `databend-common-cloud-control`, `databend-common-config`, `databend-common-exception`, `databend-common-expression`, `databend-common-functions`, `databend-common-license`, `databend-common-management`, `databend-common-meta-app`, `databend-common-pipeline`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-query"] --> N1["databend-query-task-support"] --> N2["async-backtrace"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-cloud-control](15-databend-common-cloud-control.md) · `dependencies` · `src/common/cloud_control`
- [databend / databend-common-config](51-databend-common-config.md) · `dependencies` · `src/query/config`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/query/functions`
- [databend / databend-common-license](24-databend-common-license.md) · `dependencies` · `src/common/license`
- [databend / databend-common-management](58-databend-common-management.md) · `dependencies` · `src/query/management`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-pipeline](59-databend-common-pipeline.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-settings](63-databend-common-settings.md) · `dependencies` · `src/query/settings`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/sql`
- [databend / databend-common-storages-basic](77-databend-common-storages-basic.md) · `dependencies` · `src/query/storages/basic`
- [databend / databend-common-storages-factory](78-databend-common-storages-factory.md) · `dependencies` · `src/query/storages/factory`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/query/storages/system`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/query/users`

### Manifests that reference this package

- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/task_support`

## Source coverage

This directory contains 13 tracked paths outside nested package directories. The index found declarations in 12. The following files have the most matches. Counts include fields and test helpers.

- `src/query/task_support/src/interpreters_impl.rs` · 43 matches
- `src/query/task_support/src/table_functions/task_history.rs` · 29 matches
- `src/query/task_support/src/table_functions/task_dependents.rs` · 27 matches
- `src/query/task_support/src/table_functions/task_dependents_enable.rs` · 18 matches

## Read the implementation

Source `databend/src/query/task_support/src/lib.rs:15`

```rs
mod context;
mod interpreters_impl;

pub mod system_tables;
```

Source `databend/src/query/task_support/src/context.rs:15`

```rs
use databend_common_exception::Result;

#[async_trait::async_trait]
pub trait TaskContext: Send + Sync {
```

Source `databend/src/query/task_support/src/interpreters_impl.rs:15`

```rs
use std::collections::BTreeMap;
use std::sync::Arc;
use std::time::Duration;
```

## Verification

**Change impact.** Check the contract in `databend-query` when changing `databend-query-task-support`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](67-databend-common-users.md)
