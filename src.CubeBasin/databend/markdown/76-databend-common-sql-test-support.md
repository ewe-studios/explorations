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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-config](51-databend-common-config.md) · `dependencies` · `src/query/config`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-io](23-databend-common-io.md) · `dependencies` · `src/common/io`
- [databend / databend-common-license](24-databend-common-license.md) · `dependencies` · `src/common/license`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-meta-store](46-databend-common-meta-store.md) · `dependencies` · `src/meta/store`
- [databend / databend-common-pipeline](59-databend-common-pipeline.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-settings](63-databend-common-settings.md) · `dependencies` · `src/query/settings`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/sql`
- [databend / databend-common-statistics](26-databend-common-statistics.md) · `dependencies` · `src/common/statistics`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/query/users`
- [databend / databend-storages-common-session](93-databend-storages-common-session.md) · `dependencies` · `src/query/storages/common/session`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/storages/common/table_meta`

### Manifests that reference this package

- [databend / databend-common-sql](64-databend-common-sql.md) · `dev-dependencies` · `src/query/sql/test-support`
- [databend / databend-planner-replay](68-databend-planner-replay.md) · `dependencies` · `src/query/sql/test-support`
- [databend / databend-query](62-databend-query.md) · `dev-dependencies` · `src/query/sql/test-support`

## Source coverage

This directory contains 119 tracked paths outside nested package directories. The index found declarations in 17. The following files have the most matches. Counts include fields and test helpers.

- `src/query/sql/test-support/src/lite_context.rs` · 297 matches
- `src/query/sql/test-support/src/optimizer/mod.rs` · 97 matches
- `src/query/sql/test-support/src/optimizer/replay.rs` · 50 matches
- `src/query/sql/test-support/src/lib.rs` · 2 matches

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
