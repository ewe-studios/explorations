# databend-meta-kv-tests

Provides meta kv tests support within Databend. Check the consumers below to identify which services include it.

Source `databend/src/meta/kv-tests/Cargo.toml:1`. This page covers `src/meta/kv-tests` at `7b08e8480d1c`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/meta/kv-tests"] --> N2["Cargo.toml"] --> N3["databend-meta-kv-tests"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["databend-meta-kv-tests"] --> N1["Build inputs"] --> N2["Cargo.toml"]
```

## Read the implementation

Source `databend/src/meta/kv-tests/Cargo.toml:1`

```toml
[package]
name = "databend-meta-kv-tests"
version = { workspace = true }
authors = { workspace = true }
```

Source `databend/src/meta/kv-tests/Cargo.toml:8`

```toml

[[test]]
name = "it"
path = "tests/it/main.rs"
```

Source `databend/src/meta/kv-tests/Cargo.toml:16`

```toml
databend-common-meta-app = { workspace = true }
databend-common-meta-store = { workspace = true }
databend-meta-client = { workspace = true }
databend-meta-test-harness = { workspace = true }
```

## Verification

Start with `src/meta/kv-tests/tests/it/main.rs`, `src/meta/kv-tests/tests/it/test_compress.rs`.

**Scope check.** Use `src/meta/kv-tests/Cargo.toml` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](40-databend-common-meta-process.md)
