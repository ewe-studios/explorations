# bendsql

Databend Native Command Line Tool

Source `bendsql/cli/Cargo.toml:1`. This page covers `cli` at `e01f9b1a7e28`.

## Where the code lives

`cli/src/main.rs`, `cli/src/agent/cli.rs`, `cli/frontend/build/_next/static/js/main.js`, `cli/frontend/build/_next/static/js/pages/index.js`, `cli/build.rs`, `cli/src/web.rs`.

Selected declarations and module names in source order include `main`, `CliBackend`, `set_dsn`, `start_server`, `ConnectionArgs`, `init_logging`, `Config`, `SettingsConfig`, `ExpandMode`, `Settings`, `AiOutput`, `OutputFormat`, `OutputQuoteStyle`, `TimeOption`, `ClapLoadMethod`, `ConnectionConfig`.


```mermaid
flowchart TD
    N0["bendsql source tree"] --> N1["cli"] --> N2["Cargo.toml"] --> N3["bendsql"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-client`, `databend-driver`.

Declared dependencies include `chrono`, `databend-client`, `databend-driver`, `tokio-stream`, `actix-web`, `anyhow`, `async-recursion`, `async-trait`, `agent-client-protocol`, `tokio-util`, `clap`, `comfy-table`, `csv`, `ctrlc`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["bendsql"] --> N1["chrono"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [bendsql / databend-client](04-databend-client.md) · `dependencies` · `core`
- [bendsql / databend-driver](05-databend-driver.md) · `dependencies` · `driver`

## Source coverage

This directory contains 106 tracked paths outside nested package directories. The index found declarations in 47. The following files have the most matches. Counts include fields and test helpers.

- `cli/src/config.rs` · 96 matches
- `cli/src/display.rs` · 56 matches
- `cli/src/agent/llm.rs` · 56 matches
- `cli/tests/agent_repl.py` · 55 matches

## Read the implementation

Source `bendsql/cli/src/main.rs:17`

```rs
mod agent;
mod args;
#[cfg(any(target_os = "linux", target_os = "macos"))]
mod argv_mask;
```

Source `bendsql/cli/src/agent/cli.rs:15`

```rs
use std::collections::BTreeMap;
use std::ffi::OsString;
use std::path::{Path, PathBuf};
```

Source `bendsql/cli/src/main.rs:21`

```rs
mod ast;
mod config;
mod connection;
mod display;
```

## Verification

Start with `cli/tests/00-base.result`, `cli/tests/00-base.sql`, `cli/tests/01-put.result`, `cli/tests/01-put.sh`.

**Integration check.** Resolve `chrono` in the environment that builds `bendsql`. Record the version before comparing results across deployments.

## Continue

[bendsql](00-overview.md) · [Local index](README.md) · [Next chapter](04-databend-client.md)
