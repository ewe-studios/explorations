# databend-common-sql-test-support

Provides sql test support support within Databend. Check the consumers below to identify which services include it.

Source `databend/src/query/sql/test-support/Cargo.toml:1`. This page covers `src/query/sql/test-support` at `7b08e8480d1c`.

## Where the code lives

`src/query/sql/test-support/src/lib.rs`, `src/query/sql/test-support/src/lite_context.rs`, `src/query/sql/test-support/src/optimizer/mod.rs`, `src/query/sql/test-support/src/optimizer/replay.rs`.

Selected declarations and module names in source order include `optimizer`, `lite_context`, `init_testing_globals`, `init_testing_globals_with_config`, `FrequencyStatsMap`, `LiteTableContext`, `create_state`, `accumulate`, `retract`, `merge`, `finish`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/sql/test-support"] --> N2["Cargo.toml"] --> N3["databend-common-sql-test-support"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-base`, `databend-common-catalog`, `databend-common-config`, `databend-common-exception`, `databend-common-expression`, `databend-common-io`, `databend-common-license`, `databend-common-meta-app`, `databend-common-meta-store`, `databend-common-pipeline`, `databend-common-settings`, `databend-common-sql`, `databend-common-statistics`, `databend-common-storage`, `databend-common-users`, `databend-storages-common-session`, `databend-storages-common-table-meta`.

Other manifests here that declare this name include `databend-planner-replay`.

Declared dependencies include `async-trait`, `chrono`, `databend-common-ast`, `databend-common-base`, `databend-common-catalog`, `databend-common-config`, `databend-common-exception`, `databend-common-expression`, `databend-common-io`, `databend-common-license`, `databend-common-meta-app`, `databend-common-meta-store`, `databend-common-pipeline`, `databend-common-settings`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-planner-replay"] --> N1["databend-common-sql-test-support"] --> N2["async-trait"]
```

## Read the implementation

Source `databend/src/query/sql/test-support/src/lib.rs:15`

```rs
mod lite_context;
pub mod optimizer;

pub use lite_context::FrequencyStatsMap;
```

Source `databend/src/query/sql/test-support/src/lite_context.rs:15`

```rs
use std::any::Any;
use std::collections::BTreeMap;
use std::collections::HashMap;
use std::collections::HashSet;
```

Source `databend/src/query/sql/test-support/src/lib.rs:19`

```rs
pub use lite_context::LiteTableContext;
pub use lite_context::init_testing_globals;
pub use lite_context::init_testing_globals_with_config;
pub use optimizer::*;
```

## Verification

**Change impact.** Check the contract in `databend-planner-replay` when changing `databend-common-sql-test-support`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](77-databend-common-storages-basic.md)
