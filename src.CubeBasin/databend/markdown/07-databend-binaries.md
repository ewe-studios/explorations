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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-config](51-databend-common-config.md) · `dependencies` · `src/query/config`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-license](24-databend-common-license.md) · `dependencies` · `src/common/license`
- [databend / databend-common-metrics](25-databend-common-metrics.md) · `dependencies` · `src/common/metrics`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-tracing](29-databend-common-tracing.md) · `dependencies` · `src/common/tracing`
- [databend / databend-common-version](31-databend-common-version.md) · `dependencies` · `src/common/version`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/query/ee`
- [databend / databend-meta-ver](47-databend-meta-ver.md) · `dependencies` · `src/meta/ver`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/service`
- [databend / databend-query](62-databend-query.md) · `dev-dependencies` · `src/query/service`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/storages/common/table_meta`

## Source coverage

This directory contains 8 tracked paths outside nested package directories. The index found declarations in 6. The following files have the most matches. Counts include fields and test helpers.

- `src/binaries/tool/table_meta_inspector.rs` · 10 matches
- `src/binaries/query/cmd.rs` · 10 matches
- `src/binaries/query/entry.rs` · 8 matches
- `src/binaries/query/ee_main.rs` · 5 matches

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
