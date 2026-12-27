# databend-common-settings

Defines query settings that can change behavior across sessions.

Source `databend/src/query/settings/Cargo.toml:1`. This page covers `src/query/settings` at `7b08e8480d1c`.

## Where the code lives

`src/query/settings/src/lib.rs`, `src/query/settings/src/retired.rs`, `src/query/settings/src/settings.rs`, `src/query/settings/src/settings_global.rs`, `src/query/settings/src/settings_default.rs`, `src/query/settings/src/settings_getter_setter.rs`.

Selected declarations and module names in source order include `retired`, `settings`, `settings_default`, `settings_getter_setter`, `is_rbac_upgrade_setting`, `is_retired_setting`, `ScopeLevel`, `ChangeValue`, `Settings`, `SettingsItem`, `SettingsIter`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/settings"] --> N2["Cargo.toml"] --> N3["databend-common-settings"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-base`, `databend-common-config`, `databend-common-exception`, `databend-common-io`, `databend-common-meta-app`, `databend-common-users`.

Other manifests here that declare this name include `databend-common-catalog`, `databend-query`, `databend-common-sql`, `databend-common-sql-test-support`, `databend-common-storages-parquet`, `databend-common-storages-stage`, `databend-query-task-support`.

Declared dependencies include `async-backtrace`, `chrono-tz`, `dashmap`, `databend-common-ast`, `databend-common-base`, `databend-common-config`, `databend-common-exception`, `databend-common-io`, `databend-common-meta-app`, `databend-common-users`, `itertools`, `log`, `num_cpus`, `serde`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-catalog"] --> N1["databend-common-settings"] --> N2["async-backtrace"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-config](51-databend-common-config.md) · `dependencies` · `src/query/config`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-io](23-databend-common-io.md) · `dependencies` · `src/common/io`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/query/users`
- [databend / databend-common-version](31-databend-common-version.md) · `dev-dependencies` · `src/common/version`

### Manifests that reference this package

- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/settings`
- [databend / databend-common-formats](56-databend-common-formats.md) · `dev-dependencies` · `src/query/settings`
- [databend / databend-common-sql-test-support](76-databend-common-sql-test-support.md) · `dependencies` · `src/query/settings`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/settings`
- [databend / databend-common-storages-parquet](84-databend-common-storages-parquet.md) · `dependencies` · `src/query/settings`
- [databend / databend-common-storages-stage](85-databend-common-storages-stage.md) · `dependencies` · `src/query/settings`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dev-dependencies` · `src/query/settings`
- [databend / databend-query-task-support](66-databend-query-task-support.md) · `dependencies` · `src/query/settings`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/settings`

## Source coverage

This directory contains 9 tracked paths outside nested package directories. The index found declarations in 8. The following files have the most matches. Counts include fields and test helpers.

- `src/query/settings/src/settings_getter_setter.rs` · 273 matches
- `src/query/settings/src/settings.rs` · 51 matches
- `src/query/settings/src/settings_default.rs` · 48 matches
- `src/query/settings/tests/it/setting.rs` · 13 matches

## Read the implementation

Source `databend/src/query/settings/src/lib.rs:17`

```rs
mod retired;
mod settings;
mod settings_default;
mod settings_getter_setter;
```

Source `databend/src/query/settings/src/retired.rs:20`

```rs
pub const RETIRED_SETTINGS: &[&str] = &[
    "collation",
    "dynamic_sample_time_budget_ms",
    "enable_aggregating_index_scan",
```

Source `databend/src/query/settings/src/settings.rs:15`

```rs
use std::collections::HashMap;
use std::fmt::Debug;
use std::fmt::Formatter;
use std::sync::Arc;
```

## Verification

Start with `src/query/settings/tests/it/main.rs`, `src/query/settings/tests/it/setting.rs`.

**Change impact.** Check the contract in `databend-common-catalog` when changing `databend-common-settings`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](64-databend-common-sql.md)
