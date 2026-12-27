# databend-common-meta-control

common meta control

Source `databend/src/meta/control/Cargo.toml:1`. This page covers `src/meta/control` at `7b08e8480d1c`.

## Where the code lives

`src/meta/control/src/lib.rs`, `src/meta/control/src/args.rs`, `src/meta/control/src/admin.rs`, `src/meta/control/src/import.rs`, `src/meta/control/src/reading.rs`, `src/meta/control/src/upgrade.rs`.

Selected declarations and module names in source order include `admin`, `admin_client_config`, `admin_token`, `args`, `dump_raft_log_wal`, `export_from_disk`, `export_from_grpc`, `filter_tenant`, `grpc_client_auth`, `grpc_client_config`, `import`, `keys_layout_from_grpc`, `lua_support`, `GlobalArgs`, `StatusArgs`, `ExportArgs`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/meta/control"] --> N2["Cargo.toml"] --> N3["databend-common-meta-control"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-meta-process`, `databend-common-tracing`, `databend-meta-admin`, `databend-meta-runtime`.

Other manifests here that declare this name include `databend-bendsave`, `databend-meta-binaries`.

Declared dependencies include `databend-common-meta-process`, `databend-common-tracing`, `databend-meta`, `databend-meta-admin`, `databend-meta-client`, `databend-meta-runtime`, `log`, `anyhow`, `clap`, `display-more`, `futures`, `mlua`, `raft-log`, `reqwest`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-bendsave"] --> N1["databend-common-meta-control"] --> N2["databend-common-meta-process"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dev-dependencies` · `src/meta/app`
- [databend / databend-common-meta-process](40-databend-common-meta-process.md) · `dependencies` · `src/meta/process`
- [databend / databend-common-proto-conv](41-databend-common-proto-conv.md) · `dev-dependencies` · `src/meta/proto-conv`
- [databend / databend-common-tracing](29-databend-common-tracing.md) · `dependencies` · `src/common/tracing`
- [databend / databend-meta-admin](32-databend-meta-admin.md) · `dependencies` · `src/meta/admin`
- [databend / databend-meta-runtime](43-databend-meta-runtime.md) · `dependencies` · `src/meta/runtime`

### Manifests that reference this package

- [databend / databend-bendsave](06-databend-bendsave.md) · `dependencies` · `src/meta/control`
- [databend / databend-meta-binaries](36-databend-meta-binaries.md) · `dependencies` · `src/meta/control`

## Source coverage

This directory contains 30 tracked paths outside nested package directories. The index found declarations in 20. The following files have the most matches. Counts include fields and test helpers.

- `src/meta/control/src/args.rs` · 76 matches
- `src/meta/control/src/lua_support.rs` · 52 matches
- `src/meta/control/src/admin.rs` · 22 matches
- `src/meta/control/src/lib.rs` · 16 matches

## Read the implementation

Source `databend/src/meta/control/src/lib.rs:17`

```rs
pub mod admin;
pub mod admin_client_config;
pub mod admin_token;
pub mod args;
```

Source `databend/src/meta/control/src/args.rs:15`

```rs
use clap::ArgMatches;
use clap::Args;
use clap::Command;
use clap::Error;
```

Source `databend/src/meta/control/src/lib.rs:21`

```rs
pub mod dump_raft_log_wal;
pub mod export_from_disk;
pub mod export_from_grpc;
pub mod filter_tenant;
```

## Verification

Start with `src/meta/control/tests/it/admin.rs`, `src/meta/control/tests/it/lua.rs`, `src/meta/control/tests/it/lua/test_grpc_kv.lua`, `src/meta/control/tests/it/lua/test_sleep.lua`.

**Change impact.** Check the contract in `databend-bendsave` when changing `databend-common-meta-control`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](39-databend-meta-kv-tests.md)
