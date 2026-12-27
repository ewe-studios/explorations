# databend-common-meta-api

Provides meta api support within Databend. Check the consumers below to identify which services include it.

Source `databend/src/meta/api/Cargo.toml:1`. This page covers `src/meta/api` at `7b08e8480d1c`.

## Where the code lives

`src/meta/api/src/lib.rs`, `src/meta/api/src/testing.rs`, `src/meta/api/src/kv/mod.rs`, `src/meta/api/src/txn/mod.rs`, `src/meta/api/src/txn/core.rs`, `src/meta/api/src/util/mod.rs`.

Selected declarations and module names in source order include `ValueOf`, `api_impl`, `error`, `kv`, `txn`, `util`, `auto_increment_api`, `auto_increment_api_test_suite`, `catalog_api`, `data_mask_api`, `data_retention_util`, `database_api`, `databend_common_meta_app`, `dictionary_api`, `error_util`, `errors`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/meta/api"] --> N2["Cargo.toml"] --> N3["databend-common-meta-api"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-exception`, `databend-common-expression`, `databend-common-meta-app`, `databend-common-proto-conv`.

Other manifests here that declare this name include `databend-meta-binaries`, `databend-common-meta-process`, `databend-common-meta-schema-api-test-suite`, `databend-common-catalog`, `databend-enterprise-query`, `databend-common-management`, `databend-query`, `databend-common-sql`, `databend-common-storages-system`, `databend-common-users`.

Declared dependencies include `anyhow`, `async-backtrace`, `async-trait`, `chrono`, `databend-common-base`, `databend-common-exception`, `databend-common-expression`, `databend-common-meta-app`, `databend-common-proto-conv`, `databend-meta-client`, `display-more`, `fastrace`, `futures`, `itertools`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-binaries"] --> N1["databend-common-meta-api"] --> N2["anyhow"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-meta-store](46-databend-common-meta-store.md) · `dev-dependencies` · `src/meta/store`
- [databend / databend-common-proto-conv](41-databend-common-proto-conv.md) · `dependencies` · `src/meta/proto-conv`
- [databend / databend-meta-runtime](43-databend-meta-runtime.md) · `dev-dependencies` · `src/meta/runtime`

### Manifests that reference this package

- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/meta/api`
- [databend / databend-common-management](58-databend-common-management.md) · `dependencies` · `src/meta/api`
- [databend / databend-common-meta-process](40-databend-common-meta-process.md) · `dependencies` · `src/meta/api`
- [databend / databend-common-meta-schema-api-test-suite](44-databend-common-meta-schema-api-test-suite.md) · `dependencies` · `src/meta/api`
- [databend / databend-common-meta-schema-api-tests](45-databend-common-meta-schema-api-tests.md) · `dev-dependencies` · `src/meta/api`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/meta/api`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/meta/api`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/meta/api`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/meta/api`
- [databend / databend-meta-binaries](36-databend-meta-binaries.md) · `dependencies` · `src/meta/api`
- [databend / databend-meta-kv-tests](39-databend-meta-kv-tests.md) · `dev-dependencies` · `src/meta/api`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/meta/api`

## Source coverage

This directory contains 74 tracked paths outside nested package directories. The index found declarations in 73. The following files have the most matches. Counts include fields and test helpers.

- `src/meta/api/src/kv/pb_api/tests/grpc.rs` · 37 matches
- `src/meta/api/src/api_impl/table_api.rs` · 36 matches
- `src/meta/api/src/api_impl/mod.rs` · 27 matches
- `src/meta/api/src/api_impl/materialized_view_api.rs` · 27 matches

## Read the implementation

Source `databend/src/meta/api/src/lib.rs:22`

```rs
pub type ValueOf<K> = <K as databend_meta_client::kvapi::Key>::ValueType;

pub mod api_impl;
pub mod error;
```

Source `databend/src/meta/api/src/lib.rs:26`

```rs
pub mod kv;
#[cfg(test)]
pub(crate) mod testing;
pub mod txn;
```

Source `databend/src/meta/api/src/lib.rs:30`

```rs
pub mod util;

pub(crate) use api_impl::auto_increment_api;
pub(crate) use api_impl::auto_increment_api_test_suite;
```

## Verification

Start with `src/meta/api/src/kv/pb_api/tests/grpc.rs`.

**Change impact.** Check the contract in `databend-meta-binaries` when changing `databend-common-meta-api`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](34-databend-common-meta-app-storage.md)
