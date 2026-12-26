# databend-meta-kvapi-tests

Integration tests for KVApi against a real metasrv cluster

Source `databend-meta/crates/client/kvapi-tests/Cargo.toml:1`. This page covers `crates/client/kvapi-tests` at `84ad247d07af`.

## Where the code lives

`crates/client/kvapi-tests/src/lib.rs`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/client/kvapi-tests"] --> N2["Cargo.toml"] --> N3["databend-meta-kvapi-tests"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["databend-meta-kvapi-tests"] --> N1["Selected code"] --> N2["lib.rs"]
```

## Read the implementation

Source `databend-meta/crates/client/kvapi-tests/Cargo.toml:1`

```toml
[package]
name = "databend-meta-kvapi-tests"
description = "Integration tests for KVApi against a real metasrv cluster"
version = { workspace = true }
```

Source `databend-meta/crates/client/kvapi-tests/Cargo.toml:11`

```toml
doctest = false
test = false

[[test]]
```

Source `databend-meta/crates/client/kvapi-tests/Cargo.toml:21`

```toml
databend-meta-client = { workspace = true }
databend-meta-kvapi = { workspace = true }
databend-meta-kvapi-test-suite = { workspace = true }
databend-meta-runtime-api = { workspace = true }
```

## Verification

Start with `crates/client/kvapi-tests/tests/it/main.rs`, `crates/client/kvapi-tests/tests/it/metasrv_builder.rs`, `crates/client/kvapi-tests/tests/it/test_kv_api.rs`.

**Scope check.** Use `crates/client/kvapi-tests/Cargo.toml` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](08-databend-meta-kvapi.md)
