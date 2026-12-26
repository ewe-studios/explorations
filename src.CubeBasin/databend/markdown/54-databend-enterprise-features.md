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
