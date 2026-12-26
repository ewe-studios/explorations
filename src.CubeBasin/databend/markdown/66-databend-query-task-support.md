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
