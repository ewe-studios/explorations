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
