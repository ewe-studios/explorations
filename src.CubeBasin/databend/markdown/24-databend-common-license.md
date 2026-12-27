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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`

### Manifests that reference this package

- [databend / databend-bendsave](06-databend-bendsave.md) · `dependencies` · `src/common/license`
- [databend / databend-binaries](07-databend-binaries.md) · `dependencies` · `src/common/license`
- [databend / databend-common-pipeline-transforms](75-databend-common-pipeline-transforms.md) · `dependencies` · `src/common/license`
- [databend / databend-common-sql-test-support](76-databend-common-sql-test-support.md) · `dependencies` · `src/common/license`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/common/license`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/common/license`
- [databend / databend-common-storages-stream](86-databend-common-storages-stream.md) · `dependencies` · `src/common/license`
- [databend / databend-enterprise-features](54-databend-enterprise-features.md) · `dependencies` · `src/common/license`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/common/license`
- [databend / databend-query-task-support](66-databend-query-task-support.md) · `dependencies` · `src/common/license`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/common/license`

## Source coverage

This directory contains 4 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `src/common/license/src/license.rs` · 50 matches
- `src/common/license/src/license_manager.rs` · 19 matches
- `src/common/license/src/lib.rs` · 2 matches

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
