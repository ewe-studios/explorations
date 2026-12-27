# databend-enterprise-features

Apache-2.0 enterprise feature trait boundaries

Source `databend/src/query/ee_features/Cargo.toml:1`. This page covers `src/query/ee_features` at `7b08e8480d1c`.

## Where the code lives

`src/query/ee_features/src/lib.rs`, `src/query/ee_features/src/vacuum.rs`, `src/query/ee_features/src/data_mask.rs`, `src/query/ee_features/src/fail_safe.rs`, `src/query/ee_features/src/materialized_view.rs`, `src/query/ee_features/src/row_access_policy.rs`.

Selected declarations and module names in source order include `data_mask`, `data_sharing`, `fail_safe`, `materialized_view`, `row_access_policy`, `vacuum`, `VacuumDropTablesResult`, `VacuumHandler`, `VacuumReport`, `VacuumTempOptions`, `set_vacuum_handler`, `get_vacuum_handler`, `DatamaskHandler`, `set_datamask_handler`, `get_datamask_handler`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/ee_features"] --> N2["Cargo.toml"] --> N3["databend-enterprise-features"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-catalog`, `databend-common-exception`, `databend-common-license`, `databend-common-meta-app`, `databend-common-meta-store`.

Other manifests here that declare this name include `databend-enterprise-query`, `databend-query`, `databend-common-sql`, `databend-common-storages-fuse`.

Declared dependencies include `async-trait`, `databend-common-base`, `databend-common-catalog`, `databend-common-exception`, `databend-common-license`, `databend-common-meta-app`, `databend-common-meta-store`, `databend-meta-client`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-enterprise-query"] --> N1["databend-enterprise-features"] --> N2["async-trait"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-license](24-databend-common-license.md) · `dependencies` · `src/common/license`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-meta-store](46-databend-common-meta-store.md) · `dependencies` · `src/meta/store`

### Manifests that reference this package

- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/ee_features`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/query/ee_features`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/query/ee_features`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/ee_features`

## Source coverage

This directory contains 11 tracked paths outside nested package directories. The index found declarations in 9. The following files have the most matches. Counts include fields and test helpers.

- `src/query/ee_features/src/data_sharing/types.rs` · 66 matches
- `src/query/ee_features/src/data_sharing/handler.rs` · 51 matches
- `src/query/ee_features/src/vacuum.rs` · 11 matches
- `src/query/ee_features/src/row_access_policy.rs` · 7 matches

## Read the implementation

Source `databend/src/query/ee_features/src/lib.rs:15`

```rs
pub mod data_mask;
pub mod data_sharing;
pub mod fail_safe;
pub mod materialized_view;
```

Source `databend/src/query/ee_features/src/vacuum.rs:15`

```rs
use std::collections::HashSet;
use std::sync::Arc;
use std::time::Duration;
```

Source `databend/src/query/ee_features/src/data_mask.rs:15`

```rs
use std::sync::Arc;

use databend_common_base::base::GlobalInstance;
use databend_common_exception::Result;
```

## Verification

**Change impact.** Check the contract in `databend-enterprise-query` when changing `databend-enterprise-features`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](55-databend-common-expression.md)
