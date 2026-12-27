# databend-common-version

The compilation artefact of this crate cannot be cached, so to avoid long ci compilation times, you should avoid introducing this crate in the underlying crate.

Source `databend/src/common/version/Cargo.toml:1`. This page covers `src/common/version` at `7b08e8480d1c`.

## Where the code lives

`src/common/version/src/lib.rs`, `src/common/version/build.rs`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/common/version"] --> N2["Cargo.toml"] --> N3["databend-common-version"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`.

Other manifests here that declare this name include `databend-bendsave`, `databend-binaries`, `databend-meta-binaries`, `databend-meta-cli-config`, `databend-enterprise-query`, `databend-query`.

Declared dependencies include `databend-common-base`, `semver`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-bendsave"] --> N1["databend-common-version"] --> N2["databend-common-base"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-building](13-databend-common-building.md) · `build-dependencies` · `src/common/building`

### Manifests that reference this package

- [databend / databend-bendsave](06-databend-bendsave.md) · `dependencies` · `src/common/version`
- [databend / databend-binaries](07-databend-binaries.md) · `dependencies` · `src/common/version`
- [databend / databend-common-management](58-databend-common-management.md) · `dev-dependencies` · `src/common/version`
- [databend / databend-common-settings](63-databend-common-settings.md) · `dev-dependencies` · `src/common/version`
- [databend / databend-common-users](67-databend-common-users.md) · `dev-dependencies` · `src/common/version`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/common/version`
- [databend / databend-meta-admin](32-databend-meta-admin.md) · `dev-dependencies` · `src/common/version`
- [databend / databend-meta-binaries](36-databend-meta-binaries.md) · `dependencies` · `src/common/version`
- [databend / databend-meta-cli-config](37-databend-meta-cli-config.md) · `dependencies` · `src/common/version`
- [databend / databend-query-script-udf-support](61-databend-query-script-udf-support.md) · `dev-dependencies` · `src/common/version`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/common/version`

## Source coverage

This directory contains 3 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `src/common/version/src/lib.rs` · 22 matches
- `src/common/version/build.rs` · 1 matches

## Read the implementation

Source `databend/src/common/version/src/lib.rs:18`

```rs
use std::sync::LazyLock;

use databend_common_base::base::BuildInfo;
use semver::Version;
```

Source `databend/src/common/version/src/lib.rs:23`

```rs
pub const VERGEN_GIT_SHA: &str = env!("VERGEN_GIT_SHA");

pub const VERGEN_RUSTC_SEMVER: Option<&'static str> = option_env!("VERGEN_RUSTC_SEMVER");
```

Source `databend/src/common/version/src/lib.rs:27`

```rs
pub const VERGEN_BUILD_TIMESTAMP: Option<&'static str> = option_env!("VERGEN_BUILD_TIMESTAMP");

pub const VERGEN_CARGO_FEATURES: Option<&'static str> = option_env!("VERGEN_CARGO_FEATURES");
```

## Verification

**Change impact.** Check the contract in `databend-bendsave` when changing `databend-common-version`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](32-databend-meta-admin.md)
