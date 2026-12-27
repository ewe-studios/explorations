# databend-enterprise-query

A real-time Cloud Distributed Query Engine

Source `databend/src/query/ee/Cargo.toml:1`. This page covers `src/query/ee` at `7b08e8480d1c`.

## Where the code lives

`src/query/ee/src/lib.rs`, `src/query/ee/src/enterprise_services.rs`, `src/query/ee/src/stream/mod.rs`, `src/query/ee/src/license/mod.rs`, `src/query/ee/src/storages/mod.rs`, `src/query/ee/src/data_mask/mod.rs`.

Selected declarations and module names in source order include `attach_table`, `data_mask`, `data_sharing`, `enterprise_services`, `fail_safe`, `license`, `materialized_view`, `resource_management`, `row_access_policy`, `storage_encryption`, `storages`, `stream`, `table_ref`, `test_kits`, `EnterpriseServices`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/ee"] --> N2["Cargo.toml"] --> N3["databend-enterprise-query"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-base`, `databend-common-catalog`, `databend-common-config`, `databend-common-exception`, `databend-common-expression`, `databend-common-license`, `databend-common-management`, `databend-common-meta-api`, `databend-common-meta-app`, `databend-common-meta-store`, `databend-common-sql`, `databend-common-storage`, `databend-common-storages-fuse`, `databend-common-storages-stream`, `databend-common-tracing`, `databend-common-users`, `databend-common-version`, `databend-enterprise-features`, `databend-query`, `databend-storages-common-cache`, `databend-storages-common-index`, `databend-storages-common-table-meta`.

Other manifests here that declare this name include `databend-bendsave`, `databend-binaries`.

Declared dependencies include `async-backtrace`, `async-trait`, `base64`, `chrono`, `dashmap`, `databend-common-ast`, `databend-common-base`, `databend-common-catalog`, `databend-common-config`, `databend-common-exception`, `databend-common-expression`, `databend-common-license`, `databend-common-management`, `databend-common-meta-api`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-bendsave"] --> N1["databend-enterprise-query"] --> N2["async-backtrace"]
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
- [databend / databend-common-license](24-databend-common-license.md) · `dependencies` · `src/common/license`
- [databend / databend-common-management](58-databend-common-management.md) · `dependencies` · `src/query/management`
- [databend / databend-common-meta-api](33-databend-common-meta-api.md) · `dependencies` · `src/meta/api`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-meta-store](46-databend-common-meta-store.md) · `dependencies` · `src/meta/store`
- [databend / databend-common-settings](63-databend-common-settings.md) · `dev-dependencies` · `src/query/settings`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/sql`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/query/storages/fuse`
- [databend / databend-common-storages-stream](86-databend-common-storages-stream.md) · `dependencies` · `src/query/storages/stream`
- [databend / databend-common-tracing](29-databend-common-tracing.md) · `dependencies` · `src/common/tracing`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/query/users`
- [databend / databend-common-version](31-databend-common-version.md) · `dependencies` · `src/common/version`
- [databend / databend-enterprise-features](54-databend-enterprise-features.md) · `dependencies` · `src/query/ee_features`
- [databend / databend-meta-runtime](43-databend-meta-runtime.md) · `dev-dependencies` · `src/meta/runtime`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/service`
- [databend / databend-query](62-databend-query.md) · `dev-dependencies` · `src/query/service`
- [databend / databend-storages-common-cache](89-databend-storages-common-cache.md) · `dependencies` · `src/query/storages/common/cache`
- [databend / databend-storages-common-index](90-databend-storages-common-index.md) · `dependencies` · `src/query/storages/common/index`
- [databend / databend-storages-common-io](91-databend-storages-common-io.md) · `dev-dependencies` · `src/query/storages/common/io`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/storages/common/table_meta`

### Manifests that reference this package

- [databend / databend-bendsave](06-databend-bendsave.md) · `dependencies` · `src/query/ee`
- [databend / databend-binaries](07-databend-binaries.md) · `dependencies` · `src/query/ee`
- [databend / databend-query](62-databend-query.md) · `dev-dependencies` · `src/query/ee`

## Source coverage

This directory contains 64 tracked paths outside nested package directories. The index found declarations in 63. The following files have the most matches. Counts include fields and test helpers.

- `src/query/ee/src/storages/fuse/operations/vacuum_temporary_files.rs` · 76 matches
- `src/query/ee/src/data_sharing/manager.rs` · 46 matches
- `src/query/ee/src/storages/fuse/operations/vacuum_table_v2.rs` · 39 matches
- `src/query/ee/tests/it/storages/fuse/operations/disk_cache.rs` · 38 matches

## Read the implementation

Source `databend/src/query/ee/src/lib.rs:23`

```rs
pub mod attach_table;
pub mod data_mask;
pub mod data_sharing;
pub mod enterprise_services;
```

Source `databend/src/query/ee/src/enterprise_services.rs:15`

```rs
use databend_common_config::InnerConfig;
use databend_common_exception::Result;
use databend_common_license::license_manager::LicenseManager;
use databend_query::sessions::BuildInfoRef;
```

Source `databend/src/query/ee/src/lib.rs:27`

```rs
pub mod fail_safe;
pub mod license;
pub mod materialized_view;
pub mod resource_management;
```

## Verification

Start with `src/query/ee/tests/it/data_sharing.rs`, `src/query/ee/tests/it/license/license_mgr.rs`, `src/query/ee/tests/it/license/mod.rs`, `src/query/ee/tests/it/main.rs`.

**Change impact.** Check the contract in `databend-bendsave` when changing `databend-enterprise-query`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](54-databend-enterprise-features.md)
