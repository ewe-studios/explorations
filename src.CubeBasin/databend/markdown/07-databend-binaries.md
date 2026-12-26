# databend-binaries

databend command line tools

Source `databend/src/binaries/Cargo.toml:1`. This page covers `src/binaries` at `7b08e8480d1c`.

## Where the code lives

`src/binaries/query/cmd.rs`, `src/binaries/query/entry.rs`, `src/binaries/query/ee_main.rs`, `src/binaries/tool/table_meta_inspector.rs`, `src/binaries/query/entry/python_worker_entry.rs`.

Selected declarations and module names in source order include `Cmd`, `Commands`, `MainError`, `run_cmd`, `run_main`, `init_services`, `start_services`, `main_entrypoint`, `InspectorConfig`, `try_run`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/binaries"] --> N2["Cargo.toml"] --> N3["databend-binaries"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-config`, `databend-common-exception`, `databend-common-license`, `databend-common-metrics`, `databend-common-storage`, `databend-common-tracing`, `databend-common-version`, `databend-enterprise-query`, `databend-meta-ver`, `databend-query`, `databend-storages-common-table-meta`.

Declared dependencies include `clap`, `databend-common-base`, `databend-common-config`, `databend-common-exception`, `databend-common-license`, `databend-common-metrics`, `databend-common-storage`, `databend-common-tracing`, `databend-common-version`, `databend-enterprise-query`, `databend-meta-ver`, `databend-query`, `databend-storages-common-table-meta`, `limits-rs`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-binaries"] --> N1["clap"]
```

## Read the implementation

Source `databend/src/binaries/query/cmd.rs:15`

```rs
use clap::Parser;
use clap::Subcommand;
use databend_common_config::Config;
use databend_common_config::InnerConfig;
```

Source `databend/src/binaries/query/entry.rs:17`

```rs
mod python_worker_entry;

use std::env;
use std::future::Future;
```

Source `databend/src/binaries/query/cmd.rs:19`

```rs
use databend_common_config::RetiredCliArgs;
use databend_common_exception::ErrorCode;
use databend_common_exception::Result;
use databend_common_version::DATABEND_COMMIT_VERSION;
```

## Verification

Start with `src/binaries/tests/table_meta_inspector.rs`.

**Integration check.** Resolve `clap` in the environment that builds `databend-binaries`. Record the version before comparing results across deployments.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](08-cloud-control-server.md)
