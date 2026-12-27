# databend-common-meta-app-storage

Provides meta app storage support within Databend. Check the consumers below to identify which services include it.

Source `databend/src/meta/app-storage/Cargo.toml:1`. This page covers `src/meta/app-storage` at `7b08e8480d1c`.

## Where the code lives

`src/meta/app-storage/src/lib.rs`, `src/meta/app-storage/src/storage_params.rs`, `src/meta/app-storage/src/storage_params_test.rs`.

Selected declarations and module names in source order include `storage_params`, `StorageParams`, `StorageAzblobConfig`, `StorageFsConfig`, `StorageFtpConfig`, `StorageGcsConfig`, `StorageHdfsConfig`, `S3StorageClass`, `set_s3_storage_class`, `StorageS3Config`, `StorageHttpConfig`, `StorageIpfsConfig`, `StorageObsConfig`, `StorageOssConfig`, `StorageWebhdfsConfig`, `StorageCosConfig`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/meta/app-storage"] --> N2["Cargo.toml"] --> N3["databend-common-meta-app-storage"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-exception`.

Other manifests here that declare this name include `databend-common-tracing`, `databend-common-meta-app`.

Declared dependencies include `databend-common-exception`, `serde`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-tracing"] --> N1["databend-common-meta-app-storage"] --> N2["databend-common-exception"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`

### Manifests that reference this package

- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app-storage`
- [databend / databend-common-tracing](29-databend-common-tracing.md) · `dependencies` · `src/meta/app-storage`

## Source coverage

This directory contains 4 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `src/meta/app-storage/src/storage_params.rs` · 158 matches
- `src/meta/app-storage/src/storage_params_test.rs` · 22 matches
- `src/meta/app-storage/src/lib.rs` · 2 matches

## Read the implementation

Source `databend/src/meta/app-storage/src/lib.rs:15`

```rs
mod storage_params;

pub use storage_params::*;
```

Source `databend/src/meta/app-storage/src/storage_params.rs:15`

```rs
use std::fmt::Debug;
use std::fmt::Display;
use std::fmt::Formatter;
```

Source `databend/src/meta/app-storage/src/storage_params.rs:19`

```rs
use databend_common_exception::ErrorCode;
use databend_common_exception::Result;
use serde::Deserialize;
use serde::Serialize;
```

## Verification

Start with `src/meta/app-storage/src/storage_params_test.rs`.

**Change impact.** Check the contract in `databend-common-tracing` when changing `databend-common-meta-app-storage`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](35-databend-common-meta-app.md)
