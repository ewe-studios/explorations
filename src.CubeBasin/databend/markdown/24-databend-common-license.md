# databend-common-license

Provides license support within Databend. Check the consumers below to identify which services include it.

Source `databend/src/common/license/Cargo.toml:1`. This page covers `src/common/license` at `7b08e8480d1c`.

## Where the code lives

`src/common/license/src/lib.rs`, `src/common/license/src/license.rs`, `src/common/license/src/license_manager.rs`.

Selected declarations and module names in source order include `license`, `license_manager`, `Feature`, `VerifyResult`, `LicenseAudiences`, `LicenseClaims`, `LicenseInfo`, `LicenseManager`, `LicenseManagerSwitch`, `OssLicenseManager`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/common/license"] --> N2["Cargo.toml"] --> N3["databend-common-license"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-exception`.

Other manifests here that declare this name include `databend-bendsave`, `databend-binaries`, `databend-enterprise-query`, `databend-enterprise-features`, `databend-common-pipeline-transforms`, `databend-query`, `databend-common-sql`, `databend-common-sql-test-support`, `databend-common-storages-fuse`, `databend-common-storages-stream`, `databend-query-task-support`.

Declared dependencies include `databend-common-base`, `databend-common-exception`, `display-more`, `serde`, `serde_json`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-bendsave"] --> N1["databend-common-license"] --> N2["databend-common-base"]
```

## Read the implementation

Source `databend/src/common/license/src/license.rs:15`

```rs
use std::fmt;

use databend_common_exception::ErrorCode;
use display_more::DisplayOptionExt;
```

Source `databend/src/common/license/src/license.rs:19`

```rs
use display_more::DisplaySliceExt;
use serde::Deserialize;
use serde::Deserializer;
use serde::Serialize;
```

Source `databend/src/common/license/src/license.rs:23`

```rs
use serde::de::Error;
use serde_json::Value;

// All enterprise features are defined here.
```

## Verification

**Change impact.** Check the contract in `databend-bendsave` when changing `databend-common-license`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](25-databend-common-metrics.md)
