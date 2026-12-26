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
