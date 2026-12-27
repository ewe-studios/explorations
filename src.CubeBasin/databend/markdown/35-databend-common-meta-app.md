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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-io](23-databend-common-io.md) · `dependencies` · `src/common/io`
- [databend / databend-common-meta-app-storage](34-databend-common-meta-app-storage.md) · `dependencies` · `src/meta/app-storage`

### Manifests that reference this package

- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-component](73-databend-common-component.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-config](51-databend-common-config.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-formats](56-databend-common-formats.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-management](58-databend-common-management.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-meta-api](33-databend-common-meta-api.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-meta-control](38-databend-common-meta-control.md) · `dev-dependencies` · `src/meta/app`
- [databend / databend-common-meta-process](40-databend-common-meta-process.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-meta-schema-api-test-suite](44-databend-common-meta-schema-api-test-suite.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-proto-conv](41-databend-common-proto-conv.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-settings](63-databend-common-settings.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-sql-test-support](76-databend-common-sql-test-support.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-storages-basic](77-databend-common-storages-basic.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-storages-factory](78-databend-common-storages-factory.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-storages-iceberg](80-databend-common-storages-iceberg.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-storages-information-schema](81-databend-common-storages-information-schema.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-storages-orc](82-databend-common-storages-orc.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-storages-paimon](83-databend-common-storages-paimon.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-storages-parquet](84-databend-common-storages-parquet.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-storages-stage](85-databend-common-storages-stage.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-storages-stream](86-databend-common-storages-stream.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/meta/app`
- [databend / databend-enterprise-features](54-databend-enterprise-features.md) · `dependencies` · `src/meta/app`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/meta/app`
- [databend / databend-meta-binaries](36-databend-meta-binaries.md) · `dependencies` · `src/meta/app`
- [databend / databend-meta-kv-tests](39-databend-meta-kv-tests.md) · `dev-dependencies` · `src/meta/app`
- [databend / databend-query-script-udf-support](61-databend-query-script-udf-support.md) · `dependencies` · `src/meta/app`
- [databend / databend-query-task-support](66-databend-query-task-support.md) · `dependencies` · `src/meta/app`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/meta/app`
- [databend / databend-storages-common-cache](89-databend-storages-common-cache.md) · `dev-dependencies` · `src/meta/app`
- [databend / databend-storages-common-session](93-databend-storages-common-session.md) · `dependencies` · `src/meta/app`
- [databend / databend-storages-common-stage](94-databend-storages-common-stage.md) · `dependencies` · `src/meta/app`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/meta/app`

## Source coverage

This directory contains 135 tracked paths outside nested package directories. The index found declarations in 133. The following files have the most matches. Counts include fields and test helpers.

- `src/meta/app/src/schema/table/mod.rs` · 323 matches
- `src/meta/app/src/app_error.rs` · 314 matches
- `src/meta/app/src/principal/file_format.rs` · 181 matches
- `src/meta/app/src/principal/user_stage.rs` · 111 matches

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
