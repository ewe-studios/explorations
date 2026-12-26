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
