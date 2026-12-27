# databend-common-storage

`common_storage` will provide storage related types and functions.

Source `databend/src/common/storage/Cargo.toml:1`. This page covers `src/common/storage` at `7b08e8480d1c`.

## Where the code lives

`src/common/storage/src/lib.rs`, `src/common/storage/src/copy.rs`, `src/common/storage/src/merge.rs`, `src/common/storage/src/stage.rs`, `src/common/storage/src/config.rs`, `src/common/storage/src/metrics.rs`.

Selected declarations and module names in source order include `azblob_presign`, `presign`, `config`, `endpoint_policy`, `adaptive_concurrency`, `adaptive_deleter`, `concurrent_limit_layer`, `fault_injection_layer`, `external_catalog_policy`, `http_client`, `operator`, `retry_stats`, `metrics`, `s3_region`, `column_node`, `parquet`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/common/storage"] --> N2["Cargo.toml"] --> N3["databend-common-storage"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-base`, `databend-common-exception`, `databend-common-expression`, `databend-common-meta-app`, `databend-common-metrics`.

Other manifests here that declare this name include `databend-bendsave`, `databend-binaries`, `databend-meta-binaries`, `databend-meta-cli-config`, `databend-common-catalog`, `databend-common-component`, `databend-common-config`, `databend-enterprise-query`, `databend-query-script-udf-support`, `databend-query`, `databend-common-sql`, `databend-common-sql-test-support`, `databend-common-storages-basic`, `databend-storages-common-session`, `databend-storages-common-table-meta`, `databend-common-storages-fuse`, `databend-common-storages-iceberg`, `databend-common-storages-orc`, `databend-common-storages-paimon`, `databend-common-storages-parquet`, `databend-common-storages-stage`, `databend-common-storages-stream`, `databend-common-storages-system`.

Declared dependencies include `databend-common-ast`, `databend-common-base`, `databend-common-exception`, `databend-common-expression`, `databend-common-meta-app`, `databend-common-metrics`, `ahash`, `anyhow`, `arrow-schema`, `async-backtrace`, `async-trait`, `base64`, `borsh`, `chrono`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-bendsave"] --> N1["databend-common-storage"] --> N2["databend-common-ast"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-metrics](25-databend-common-metrics.md) · `dependencies` · `src/common/metrics`

### Manifests that reference this package

- [databend / databend-bendsave](06-databend-bendsave.md) · `dependencies` · `src/common/storage`
- [databend / databend-binaries](07-databend-binaries.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-component](73-databend-common-component.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-config](51-databend-common-config.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-sql-test-support](76-databend-common-sql-test-support.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-storages-basic](77-databend-common-storages-basic.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-storages-iceberg](80-databend-common-storages-iceberg.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-storages-orc](82-databend-common-storages-orc.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-storages-paimon](83-databend-common-storages-paimon.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-storages-parquet](84-databend-common-storages-parquet.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-storages-stage](85-databend-common-storages-stage.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-storages-stream](86-databend-common-storages-stream.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/common/storage`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/common/storage`
- [databend / databend-meta-binaries](36-databend-meta-binaries.md) · `dependencies` · `src/common/storage`
- [databend / databend-meta-cli-config](37-databend-meta-cli-config.md) · `dependencies` · `src/common/storage`
- [databend / databend-query-script-udf-support](61-databend-query-script-udf-support.md) · `dependencies` · `src/common/storage`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/common/storage`
- [databend / databend-storages-common-cache](89-databend-storages-common-cache.md) · `dev-dependencies` · `src/common/storage`
- [databend / databend-storages-common-session](93-databend-storages-common-session.md) · `dependencies` · `src/common/storage`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/common/storage`

## Source coverage

This directory contains 33 tracked paths outside nested package directories. The index found declarations in 32. The following files have the most matches. Counts include fields and test helpers.

- `src/common/storage/tests/it/adaptive_deleter.rs` · 91 matches
- `src/common/storage/src/azblob_presign.rs` · 77 matches
- `src/common/storage/src/operator.rs` · 69 matches
- `src/common/storage/src/fault_injection_layer.rs` · 60 matches

## Read the implementation

Source `databend/src/common/storage/src/lib.rs:39`

```rs
mod azblob_presign;
pub use azblob_presign::AzblobPresignOp;
pub use azblob_presign::azblob_user_delegation_presign;
pub use azblob_presign::azblob_user_delegation_presign_config;
```

Source `databend/src/common/storage/src/lib.rs:44`

```rs
mod presign;
pub use presign::DEFAULT_PRESIGN_EXPIRE_SECS;
pub use presign::StagePresignOp;
pub use presign::presign_stage_object;
```

Source `databend/src/common/storage/src/lib.rs:48`

```rs
pub use presign::resolve_presign_expire;

mod config;
mod endpoint_policy;
```

## Verification

Start with `src/common/storage/tests/it/adaptive_concurrency.rs`, `src/common/storage/tests/it/adaptive_deleter.rs`, `src/common/storage/tests/it/column_node.rs`, `src/common/storage/tests/it/external_catalog_policy.rs`.

**Change impact.** Check the contract in `databend-bendsave` when changing `databend-common-storage`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](28-databend-common-timezone.md)
