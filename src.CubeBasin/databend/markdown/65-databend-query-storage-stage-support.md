# databend-query-storage-stage-support

Storage stage support integrations for Databend query

Source `databend/src/query/storage_stage_support/Cargo.toml:1`. This page covers `src/query/storage_stage_support` at `7b08e8480d1c`.

## Where the code lives

`src/query/storage_stage_support/src/lib.rs`.

Selected declarations and module names in source order include `databend_common_storages_stage`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/storage_stage_support"] --> N2["Cargo.toml"] --> N3["databend-query-storage-stage-support"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-storages-stage`.

Other manifests here that declare this name include `databend-query`.

Declared dependencies include `databend-common-storages-stage`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-query"] --> N1["databend-query-storage-stage-support"] --> N2["databend-common-storages-stage"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-storages-stage](85-databend-common-storages-stage.md) · `dependencies` · `src/query/storages/stage`

### Manifests that reference this package

- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/storage_stage_support`

## Read the implementation

Source `databend/src/query/storage_stage_support/src/lib.rs:16`

```rs
pub use databend_common_storages_stage::ArrowIpcMode;
#[cfg(feature = "storage-stage")]
pub use databend_common_storages_stage::BytesBatch;
#[cfg(feature = "storage-stage")]
```

Source `databend/src/query/storage_stage_support/src/lib.rs:20`

```rs
pub use databend_common_storages_stage::BytesReader;
#[cfg(feature = "storage-stage")]
pub use databend_common_storages_stage::Decompressor;
#[cfg(feature = "storage-stage")]
```

Source `databend/src/query/storage_stage_support/src/lib.rs:24`

```rs
pub use databend_common_storages_stage::InferSchemaPartInfo;
#[cfg(feature = "storage-stage")]
pub use databend_common_storages_stage::LoadContext;
#[cfg(feature = "storage-stage")]
```

## Verification

**Change impact.** Check the contract in `databend-query` when changing `databend-query-storage-stage-support`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](66-databend-query-task-support.md)
