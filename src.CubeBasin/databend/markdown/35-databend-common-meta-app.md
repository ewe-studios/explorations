# databend-common-meta-app

This crate defines meta data types used by meta-client application, e.g.

Source `databend/src/meta/app/Cargo.toml:1`. This page covers `src/meta/app` at `7b08e8480d1c`.

## Where the code lives

`src/meta/app/src/lib.rs`, `src/meta/app/src/schema/index.rs`, `src/meta/app/src/data_id.rs`, `src/meta/app/src/value_id.rs`, `src/meta/app/src/app_error.rs`, `src/meta/app/src/data_share.rs`.

Selected declarations and module names in source order include `app_error`, `data_id`, `data_mask`, `data_share`, `principal`, `schema`, `storage`, `tenant`, `tenant_key`, `value_id`, `id_generator`, `row_access_policy`, `key_with_tenant`, `meta_service_key_error`, `IndexType`, `IndexMeta`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/meta/app"] --> N2["Cargo.toml"] --> N3["databend-common-meta-app"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-exception`, `databend-common-expression`, `databend-common-io`, `databend-common-meta-app-storage`.

Other manifests here that declare this name include `databend-common-storage`, `databend-common-meta-api`, `databend-meta-binaries`, `databend-common-meta-process`, `databend-common-proto-conv`, `databend-common-meta-schema-api-test-suite`, `databend-common-catalog`, `databend-common-component`, `databend-common-config`, `databend-enterprise-query`, `databend-enterprise-features`, `databend-common-formats`, `databend-common-management`, `databend-query-script-udf-support`, `databend-query`, `databend-common-settings`, `databend-common-sql`, `databend-common-sql-test-support`, `databend-common-storages-basic`, `databend-storages-common-session`, `databend-storages-common-stage`, `databend-storages-common-table-meta`, `databend-common-storages-factory`, `databend-common-storages-fuse`, `databend-common-storages-iceberg`, `databend-common-storages-information-schema`, `databend-common-storages-orc`, `databend-common-storages-paimon`, `databend-common-storages-parquet`, `databend-common-storages-stage`, `databend-common-storages-stream`, `databend-common-storages-system`, `databend-query-task-support`, `databend-common-users`.

Declared dependencies include `anyerror`, `base64`, `chrono`, `databend-base`, `databend-common-ast`, `databend-common-exception`, `databend-common-expression`, `databend-common-io`, `databend-common-meta-app-storage`, `databend-meta-client`, `derive_more`, `display-more`, `encoding_rs`, `enumflags2`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-storage"] --> N1["databend-common-meta-app"] --> N2["anyerror"]
```

## Read the implementation

Source `databend/src/meta/app/src/lib.rs:26`

```rs
pub mod app_error;
pub mod data_id;
pub mod data_mask;
pub mod data_share;
```

Source `databend/src/meta/app/src/schema/index.rs:15`

```rs
use std::collections::HashMap;
use std::fmt;
use std::fmt::Display;
use std::fmt::Formatter;
```

Source `databend/src/meta/app/src/lib.rs:30`

```rs
pub mod principal;
pub mod schema;
pub mod storage;
pub mod tenant;
```

## Verification

Start with `src/meta/app/tests/it/file_format.rs`, `src/meta/app/tests/it/main.rs`, `src/meta/app/tests/it/user_grant.rs`, `src/meta/app/tests/it/user_info.rs`.

**Change impact.** Check the contract in `databend-common-storage` when changing `databend-common-meta-app`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](36-databend-meta-binaries.md)
