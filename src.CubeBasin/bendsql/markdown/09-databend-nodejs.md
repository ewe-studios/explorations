# databend-nodejs

Packages native Databend access for Node.js applications.

Source `bendsql/bindings/nodejs/Cargo.toml:1`. This page covers `bindings/nodejs` at `e01f9b1a7e28`.


```mermaid
flowchart TD
    N0["bendsql source tree"] --> N1["bindings/nodejs"] --> N2["Cargo.toml"] --> N3["databend-nodejs"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-driver`, `databend-driver-core`.

Declared dependencies include `chrono`, `databend-driver`, `databend-driver-core`, `env_logger`, `tokio-stream`, `napi`, `napi-derive`, `once_cell`, `serde_json`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-nodejs"] --> N1["chrono"]
```

## Read the implementation

Source `bendsql/bindings/nodejs/Cargo.toml:1`

```toml
[package]
name = "databend-nodejs"
publish = false
```

Source `bendsql/bindings/nodejs/Cargo.toml:12`

```toml
crate-type = ["cdylib"]
doc = false

[dependencies]
```

Source `bendsql/bindings/nodejs/Cargo.toml:23`

```toml
    "napi6",
    "async",
    "serde-json",
    "chrono_date",
```

## Verification

**Integration check.** Resolve `chrono` in the environment that builds `databend-nodejs`. Record the version before comparing results across deployments.

## Continue

[bendsql](00-overview.md) · [Local index](README.md) · [Next chapter](10-databend-driver.md)
