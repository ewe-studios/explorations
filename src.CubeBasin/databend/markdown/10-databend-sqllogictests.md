# databend-sqllogictests

Databend-Sqllogictests is a testing tool to verify the correctness of Databend.

Source `databend/tests/sqllogictests/Cargo.toml:1`. This page covers `tests/sqllogictests` at `7b08e8480d1c`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["tests/sqllogictests"] --> N2["Cargo.toml"] --> N3["databend-sqllogictests"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-exception`.

Declared dependencies include `async-trait`, `clap`, `cookie`, `databend-common-exception`, `env_logger`, `futures-util`, `glob`, `mysql_async`, `rand`, `regex`, `reqwest`, `serde`, `serde_json`, `sqllogictest`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-sqllogictests"] --> N1["async-trait"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`

## Source coverage

This directory contains 1432 tracked paths outside nested package directories. The index found declarations in 17. The following files have the most matches. Counts include fields and test helpers.

- `tests/sqllogictests/src/report.rs` · 31 matches
- `tests/sqllogictests/src/util.rs` · 29 matches
- `tests/sqllogictests/src/schedule.rs` · 27 matches
- `tests/sqllogictests/src/main.rs` · 27 matches

## Read the implementation

Source `databend/tests/sqllogictests/Cargo.toml:1`

```toml
[package]
categories = ["command-line-utilities", "development-tools::build-utils"]
description = "Databend-Sqllogictests is a testing tool to verify the correctness of Databend."
keywords = ["sqllogictest"]
```

Source `databend/tests/sqllogictests/Cargo.toml:15`

```toml
name = "databend-sqllogictests"

[dependencies]
async-trait = { workspace = true }
```

Source `databend/tests/sqllogictests/Cargo.toml:29`

```toml
serde = { workspace = true }
serde_json = { workspace = true }
sqllogictest = { workspace = true }
thiserror = { workspace = true }
```

## Verification

Start with `tests/sqllogictests/Cargo.toml`, `tests/sqllogictests/README.md`, `tests/sqllogictests/src/arg.rs`, `tests/sqllogictests/src/client/global_cookie_store.rs`.

**Integration check.** Resolve `async-trait` in the environment that builds `databend-sqllogictests`. Record the version before comparing results across deployments.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](11-udf-server.md)
