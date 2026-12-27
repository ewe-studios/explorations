# databend-common-management

Provides management support within Databend. Check the consumers below to identify which services include it.

Source `databend/src/query/management/Cargo.toml:1`. This page covers `src/query/management` at `7b08e8480d1c`.

## Where the code lives

`src/query/management/src/lib.rs`, `src/query/management/src/errors.rs`, `src/query/management/src/connection.rs`, `src/query/management/src/file_format.rs`, `src/query/management/src/client_session.rs`, `src/query/management/src/network_policy.rs`.

Selected declarations and module names in source order include `udf`, `errors`, `task`, `client_session`, `connection`, `file_format`, `network_policy`, `password_policy`, `procedure`, `quota`, `role`, `serde`, `setting`, `stage`, `user`, `warehouse`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/management"] --> N2["Cargo.toml"] --> N3["databend-common-management"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-base`, `databend-common-exception`, `databend-common-functions`, `databend-common-meta-api`, `databend-common-meta-app`, `databend-common-meta-store`, `databend-common-proto-conv`, `databend-meta-plugin-cache`, `databend-meta-runtime`.

Other manifests here that declare this name include `databend-enterprise-query`, `databend-query`, `databend-common-sql`, `databend-common-storages-system`, `databend-query-task-support`, `databend-common-users`.

Declared dependencies include `async-backtrace`, `async-trait`, `chrono`, `chrono-tz`, `cron`, `databend-base`, `databend-common-ast`, `databend-common-base`, `databend-common-exception`, `databend-common-functions`, `databend-common-meta-api`, `databend-common-meta-app`, `databend-common-meta-store`, `databend-common-proto-conv`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-enterprise-query"] --> N1["databend-common-management"] --> N2["async-backtrace"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dev-dependencies` · `src/query/expression`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/query/functions`
- [databend / databend-common-meta-api](33-databend-common-meta-api.md) · `dependencies` · `src/meta/api`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-meta-store](46-databend-common-meta-store.md) · `dependencies` · `src/meta/store`
- [databend / databend-common-proto-conv](41-databend-common-proto-conv.md) · `dependencies` · `src/meta/proto-conv`
- [databend / databend-common-version](31-databend-common-version.md) · `dev-dependencies` · `src/common/version`
- [databend / databend-meta-plugin-cache](70-databend-meta-plugin-cache.md) · `dependencies` · `src/meta/plugins/cache`
- [databend / databend-meta-runtime](43-databend-meta-runtime.md) · `dependencies` · `src/meta/runtime`

### Manifests that reference this package

- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/management`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/query/management`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/query/management`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/query/management`
- [databend / databend-query-task-support](66-databend-query-task-support.md) · `dependencies` · `src/query/management`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/management`

## Source coverage

This directory contains 52 tracked paths outside nested package directories. The index found declarations in 51. The following files have the most matches. Counts include fields and test helpers.

- `src/query/management/src/warehouse/warehouse_mgr.rs` · 71 matches
- `src/query/management/tests/it/warehouse.rs` · 47 matches
- `src/query/management/src/warehouse/warehouse_api.rs` · 36 matches
- `src/query/management/src/role/role_mgr.rs` · 31 matches

## Read the implementation

Source `databend/src/query/management/src/lib.rs:18`

```rs
mod connection;
mod file_format;
mod network_policy;
mod password_policy;
```

Source `databend/src/query/management/src/lib.rs:22`

```rs
mod quota;
mod role;
mod serde;
mod setting;
```

Source `databend/src/query/management/src/lib.rs:26`

```rs
mod stage;
pub mod udf;
mod user;
mod warehouse;
```

## Verification

Start with `src/query/management/tests/it/empty_kv.rs`, `src/query/management/tests/it/main.rs`, `src/query/management/tests/it/owned_object_ownership.rs`, `src/query/management/tests/it/quota.rs`.

**Change impact.** Check the contract in `databend-enterprise-query` when changing `databend-common-management`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](59-databend-common-pipeline.md)
