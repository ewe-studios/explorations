# databend-client

Databend Client for Rust

Source `bendsql/core/Cargo.toml:1`. This page covers `core` at `e01f9b1a7e28`.

## Where the code lives

`core/src/lib.rs`, `core/src/auth.rs`, `core/src/mask.rs`, `core/src/error.rs`, `core/src/login.rs`, `core/src/pages.rs`.

Selected declarations and module names in source order include `schema`, `sql_state`, `auth`, `client`, `cloud_api`, `error`, `error_code`, `mask`, `pages`, `presign`, `response`, `settings`, `stage`.


```mermaid
flowchart TD
    N0["bendsql source tree"] --> N1["core"] --> N2["Cargo.toml"] --> N3["databend-client"]
```

## Dependency boundary

Other manifests here that declare this name include `bendsql`, `databend-driver`, `databend-driver-core`.

Declared dependencies include `tokio-stream`, `arrow-array`, `arrow-ipc`, `arrow-schema`, `base64`, `bytes`, `chrono-tz`, `cookie`, `databend-common-ast`, `jsonwebtoken`, `log`, `once_cell`, `parking_lot`, `pem`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["bendsql"] --> N1["databend-client"] --> N2["tokio-stream"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Manifests that reference this package

- [bendsql / bendsql](03-bendsql.md) · `dependencies` · `core`
- [bendsql / databend-driver-core](08-databend-driver-core.md) · `dependencies` · `core`
- [bendsql / databend-driver](05-databend-driver.md) · `dependencies` · `core`

## Source coverage

This directory contains 36 tracked paths outside nested package directories. The index found declarations in 33. The following files have the most matches. Counts include fields and test helpers.

- `core/src/client.rs` · 216 matches
- `core/src/error.rs` · 91 matches
- `core/src/schema.rs` · 78 matches
- `core/tests/core/retry.rs` · 64 matches

## Read the implementation

Source `bendsql/core/src/lib.rs:15`

```rs
mod client;
mod cloud_api;

mod auth;
```

Source `bendsql/core/src/lib.rs:19`

```rs
mod error;
mod error_code;
mod global_cookie_store;
mod login;
```

Source `bendsql/core/src/lib.rs:23`

```rs
mod mask;
mod pages;
mod presign;
mod request;
```

## Verification

Start with `core/tests/core/common/mod.rs`, `core/tests/core/data/sample.csv`, `core/tests/core/main.rs`, `core/tests/core/retry.rs`.

**Change impact.** Check the contract in `bendsql` when changing `databend-client`. A package test can pass while its caller still expects the earlier interface.

## Continue

[bendsql](00-overview.md) · [Local index](README.md) · [Next chapter](05-databend-driver.md)
