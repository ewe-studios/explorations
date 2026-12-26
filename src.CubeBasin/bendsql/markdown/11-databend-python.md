# databend-python

Packages the Databend driver for Python consumers.

Source `bendsql/bindings/python/Cargo.toml:1`. This page covers `bindings/python` at `e01f9b1a7e28`.


```mermaid
flowchart TD
    N0["bendsql source tree"] --> N1["bindings/python"] --> N2["Cargo.toml"] --> N3["databend-python"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-driver`, `databend-driver-core`.

Declared dependencies include `chrono`, `databend-driver`, `databend-driver-core`, `tokio-stream`, `serde_json`, `ctor`, `env_logger`, `once_cell`, `pyo3`, `pyo3-async-runtimes`, `tokio`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-python"] --> N1["chrono"]
```

## Read the implementation

Source `bendsql/bindings/python/Cargo.toml:1`

```toml
[package]
name = "databend-python"
publish = false
```

Source `bendsql/bindings/python/Cargo.toml:11`

```toml
crate-type = ["cdylib"]
name = "databend_driver"
doc = false
```

Source `bendsql/bindings/python/Cargo.toml:22`

```toml
ctor = "0.2"
env_logger = "0.11.8"
once_cell = "1.21"
pyo3 = { version = "0.29", features = ["extension-module", "chrono", "chrono-tz"] }
```

## Verification

**Integration check.** Resolve `chrono` in the environment that builds `databend-python`. Record the version before comparing results across deployments.

## Continue

[bendsql](00-overview.md) · [Local index](README.md) · [Next chapter](12-databend-driver.md)
