# databend-common-meta-schema-api-tests

Integration tests for SchemaApi and AutoIncrementApi against metasrv

Source `databend/src/meta/schema-api-tests/Cargo.toml:1`. This page covers `src/meta/schema-api-tests` at `7b08e8480d1c`.

## Where the code lives

`src/meta/schema-api-tests/src/lib.rs`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/meta/schema-api-tests"] --> N2["Cargo.toml"] --> N3["databend-common-meta-schema-api-tests"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["databend-common-meta-schema-api-tests"] --> N1["Selected code"] --> N2["lib.rs"]
```

## Read the implementation

Source `databend/src/meta/schema-api-tests/Cargo.toml:1`

```toml
[package]
name = "databend-common-meta-schema-api-tests"
description = "Integration tests for SchemaApi and AutoIncrementApi against metasrv"
version = { workspace = true }
```

Source `databend/src/meta/schema-api-tests/Cargo.toml:11`

```toml
doctest = false
test = false

[dev-dependencies]
```

Source `databend/src/meta/schema-api-tests/Cargo.toml:21`

```toml
databend-meta-runtime = { workspace = true }
databend-meta-test-harness = { workspace = true }
fastrace = { workspace = true }
test-harness = { workspace = true }
```

## Verification

Start with `src/meta/schema-api-tests/tests/it/main.rs`, `src/meta/schema-api-tests/tests/it/metasrv_builder.rs`, `src/meta/schema-api-tests/tests/it/test_auto_increment_api.rs`, `src/meta/schema-api-tests/tests/it/test_schema_api.rs`.

**Scope check.** Use `src/meta/schema-api-tests/Cargo.toml` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](46-databend-common-meta-store.md)
