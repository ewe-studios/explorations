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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend-meta / databend-meta-client](05-databend-meta-client.md) · `dev-dependencies` · `crates/client/client`
- [databend-meta / databend-meta-kvapi-test-suite](06-databend-meta-kvapi-test-suite.md) · `dev-dependencies` · `crates/client/kvapi-test-suite`
- [databend-meta / databend-meta-kvapi](08-databend-meta-kvapi.md) · `dev-dependencies` · `crates/client/kvapi`
- [databend-meta / databend-meta-runtime-api](11-databend-meta-runtime-api.md) · `dev-dependencies` · `crates/common/runtime-api`
- [databend-meta / databend-meta-test-harness](12-databend-meta-test-harness.md) · `dev-dependencies` · `crates/common/test-harness`

## Source coverage

This directory contains 5 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `crates/client/kvapi-tests/tests/it/metasrv_builder.rs` · 8 matches
- `crates/client/kvapi-tests/tests/it/main.rs` · 2 matches
- `crates/client/kvapi-tests/tests/it/test_kv_api.rs` · 1 matches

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
