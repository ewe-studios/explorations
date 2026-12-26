# databend-common-cloud-control

Provides cloud control support within Databend. Check the consumers below to identify which services include it.

Source `databend/src/common/cloud_control/Cargo.toml:1`. This page covers `src/common/cloud_control` at `7b08e8480d1c`.

## Where the code lives

`src/common/cloud_control/src/lib.rs`, `src/common/cloud_control/build.rs`, `src/common/cloud_control/src/cloud_api.rs`, `src/common/cloud_control/src/task_utils.rs`, `src/common/cloud_control/src/task_client.rs`, `src/common/cloud_control/src/client_config.rs`.

Selected declarations and module names in source order include `billing_client`, `client_config`, `cloud_api`, `notification_client`, `notification_utils`, `task_client`, `task_utils`, `worker_client`, `pb`, `utils`, `prost`, `CloudControlApiProvider`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/common/cloud_control"] --> N2["Cargo.toml"] --> N3["databend-common-cloud-control"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-exception`.

Other manifests here that declare this name include `databend-query`, `databend-common-sql`, `databend-common-storages-system`, `databend-query-task-support`.

Declared dependencies include `databend-common-base`, `databend-common-exception`, `async-backtrace`, `chrono`, `prost`, `serde`, `tonic`, `tonic-prost`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-query"] --> N1["databend-common-cloud-control"] --> N2["databend-common-base"]
```

## Read the implementation

Source `databend/src/common/cloud_control/src/lib.rs:15`

```rs
pub mod billing_client;
pub mod client_config;
pub mod cloud_api;
pub mod notification_client;
```

Source `databend/src/common/cloud_control/build.rs:19`

```rs
use std::env;
use std::fs;
use std::io::Error;
use std::io::Result;
```

Source `databend/src/common/cloud_control/src/cloud_api.rs:15`

```rs
use std::sync::Arc;
use std::time::Duration;

use databend_common_base::base::GlobalInstance;
```

## Verification

Start with `src/common/cloud_control/tests/it/billing_client.rs`, `src/common/cloud_control/tests/it/main.rs`, `src/common/cloud_control/tests/it/notification_utils.rs`, `src/common/cloud_control/tests/it/task_client.rs`.

**Change impact.** Check the contract in `databend-query` when changing `databend-common-cloud-control`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](16-databend-common-column.md)
