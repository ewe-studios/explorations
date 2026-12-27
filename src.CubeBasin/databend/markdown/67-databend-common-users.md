# databend-common-users

Manages database user information and access settings.

Source `databend/src/query/users/Cargo.toml:1`. This page covers `src/query/users` at `7b08e8480d1c`.

## Where the code lives

`src/query/users/src/lib.rs`, `src/query/users/src/user.rs`, `src/query/users/src/builtin.rs`, `src/query/users/src/role_mgr.rs`, `src/query/users/src/user_api.rs`, `src/query/users/src/user_mgr.rs`.

Selected declarations and module names in source order include `builtin`, `connection`, `external_access`, `file_format`, `role_cache_mgr`, `role_util`, `security_policy_cache`, `databend_common_meta_app`, `jwt`, `password_policy`, `user`, `user_api`, `visibility_checker`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/users"] --> N2["Cargo.toml"] --> N3["databend-common-users"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-base`, `databend-common-config`, `databend-common-exception`, `databend-common-hashtable`, `databend-common-management`, `databend-common-meta-api`, `databend-common-meta-app`, `databend-common-meta-store`, `databend-common-metrics`, `databend-meta-plugin-cache`.

Other manifests here that declare this name include `databend-bendsave`, `databend-common-catalog`, `databend-enterprise-query`, `databend-query-script-udf-support`, `databend-query`, `databend-common-settings`, `databend-common-sql`, `databend-common-sql-test-support`, `databend-common-storages-fuse`, `databend-common-storages-iceberg`, `databend-common-storages-paimon`, `databend-common-storages-system`, `databend-query-task-support`.

Declared dependencies include `async-backtrace`, `base64`, `chrono`, `cidr`, `dashmap`, `databend-common-ast`, `databend-common-base`, `databend-common-config`, `databend-common-exception`, `databend-common-hashtable`, `databend-common-management`, `databend-common-meta-api`, `databend-common-meta-app`, `databend-common-meta-store`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-bendsave"] --> N1["databend-common-users"] --> N2["async-backtrace"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-config](51-databend-common-config.md) · `dependencies` · `src/query/config`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dev-dependencies` · `src/query/expression`
- [databend / databend-common-hashtable](21-databend-common-hashtable.md) · `dependencies` · `src/common/hashtable`
- [databend / databend-common-management](58-databend-common-management.md) · `dependencies` · `src/query/management`
- [databend / databend-common-meta-api](33-databend-common-meta-api.md) · `dependencies` · `src/meta/api`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-meta-store](46-databend-common-meta-store.md) · `dependencies` · `src/meta/store`
- [databend / databend-common-metrics](25-databend-common-metrics.md) · `dependencies` · `src/common/metrics`
- [databend / databend-common-version](31-databend-common-version.md) · `dev-dependencies` · `src/common/version`
- [databend / databend-meta-plugin-cache](70-databend-meta-plugin-cache.md) · `dependencies` · `src/meta/plugins/cache`
- [databend / databend-meta-runtime](43-databend-meta-runtime.md) · `dev-dependencies` · `src/meta/runtime`

### Manifests that reference this package

- [databend / databend-bendsave](06-databend-bendsave.md) · `dependencies` · `src/query/users`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/users`
- [databend / databend-common-settings](63-databend-common-settings.md) · `dependencies` · `src/query/users`
- [databend / databend-common-sql-test-support](76-databend-common-sql-test-support.md) · `dependencies` · `src/query/users`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/users`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/query/users`
- [databend / databend-common-storages-iceberg](80-databend-common-storages-iceberg.md) · `dependencies` · `src/query/users`
- [databend / databend-common-storages-paimon](83-databend-common-storages-paimon.md) · `dependencies` · `src/query/users`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/query/users`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/query/users`
- [databend / databend-query-script-udf-support](61-databend-query-script-udf-support.md) · `dependencies` · `src/query/users`
- [databend / databend-query-task-support](66-databend-query-task-support.md) · `dependencies` · `src/query/users`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/users`

## Source coverage

This directory contains 37 tracked paths outside nested package directories. The index found declarations in 36. The following files have the most matches. Counts include fields and test helpers.

- `src/query/users/src/visibility_checker.rs` · 80 matches
- `src/query/users/src/jwt/jwk.rs` · 43 matches
- `src/query/users/src/user_api.rs` · 42 matches
- `src/query/users/src/password_policy.rs` · 38 matches

## Read the implementation

Source `databend/src/query/users/src/lib.rs:24`

```rs
mod jwt;
mod network_policy;
mod password_policy;
mod role_mgr;
```

Source `databend/src/query/users/src/lib.rs:28`

```rs
mod user;
mod user_api;
mod user_mgr;
mod user_stage;
```

Source `databend/src/query/users/src/lib.rs:32`

```rs
mod user_udf;
mod visibility_checker;

pub mod builtin;
```

## Verification

Start with `src/query/users/tests/it/external_access.rs`, `src/query/users/tests/it/jwt/authenticator.rs`, `src/query/users/tests/it/jwt/jwk.rs`, `src/query/users/tests/it/jwt/mod.rs`.

**Change impact.** Check the contract in `databend-bendsave` when changing `databend-common-users`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](68-databend-planner-replay.md)
