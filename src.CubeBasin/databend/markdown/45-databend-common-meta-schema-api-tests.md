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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-meta-api](33-databend-common-meta-api.md) · `dev-dependencies` · `src/meta/api`
- [databend / databend-common-meta-schema-api-test-suite](44-databend-common-meta-schema-api-test-suite.md) · `dev-dependencies` · `src/meta/schema-api-test-suite`
- [databend / databend-common-meta-store](46-databend-common-meta-store.md) · `dev-dependencies` · `src/meta/store`
- [databend / databend-meta-runtime](43-databend-meta-runtime.md) · `dev-dependencies` · `src/meta/runtime`

## Source coverage

This directory contains 6 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `src/meta/schema-api-tests/tests/it/metasrv_builder.rs` · 5 matches
- `src/meta/schema-api-tests/tests/it/main.rs` · 3 matches
- `src/meta/schema-api-tests/tests/it/test_schema_api.rs` · 2 matches
- `src/meta/schema-api-tests/tests/it/test_auto_increment_api.rs` · 1 matches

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
