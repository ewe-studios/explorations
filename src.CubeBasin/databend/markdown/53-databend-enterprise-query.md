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
