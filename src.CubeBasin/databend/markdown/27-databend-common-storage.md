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
