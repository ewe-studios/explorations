# databend-meta-client

common meta grpc

Source `databend-meta/crates/client/client/Cargo.toml:1`. This page covers `crates/client/client` at `84ad247d07af`.

## Where the code lives

`crates/client/client/src/lib.rs`, `crates/client/client/src/pool.rs`, `crates/client/client/src/secret.rs`, `crates/client/client/src/message.rs`, `crates/client/client/src/required.rs`, `crates/client/client/src/endpoints.rs`.

Selected declarations and module names in source order include `endpoints`, `errors`, `required`, `channel_manager`, `client_conf`, `client_handle`, `databend_meta_version`, `grpc_action`, `grpc_client`, `message`, `secret`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/client/client"] --> N2["Cargo.toml"] --> N3["databend-meta-client"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta-client-types`, `databend-meta-kvapi`, `databend-meta-kvapi-test-suite`, `databend-meta-runtime-api`, `databend-meta-version`.

Other manifests here that declare this name include `databend-meta-benchmark`, `databend-meta-compat-new`, `databend-meta-compat-v1-2-873`, `databend-meta-compat-old`, `databend-meta-compat-v260629-12-0`, `databend-meta-compat-v260629-7-0`.

Declared dependencies include `anyerror`, `arrow-flight`, `async-backtrace`, `async-trait`, `chrono`, `databend-base`, `databend-meta-client-types`, `databend-meta-kvapi`, `databend-meta-kvapi-test-suite`, `databend-meta-runtime-api`, `databend-meta-version`, `derive_more`, `display-more`, `fastrace`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-benchmark"] --> N1["databend-meta-client"] --> N2["anyerror"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend-meta / databend-meta-client-types](09-databend-meta-client-types.md) · `dependencies` · `crates/client/types`
- [databend-meta / databend-meta-kvapi-test-suite](06-databend-meta-kvapi-test-suite.md) · `dependencies` · `crates/client/kvapi-test-suite`
- [databend-meta / databend-meta-kvapi](08-databend-meta-kvapi.md) · `dependencies` · `crates/client/kvapi`
- [databend-meta / databend-meta-runtime-api](11-databend-meta-runtime-api.md) · `dependencies` · `crates/common/runtime-api`
- [databend-meta / databend-meta-version](13-databend-meta-version.md) · `dependencies` · `crates/common/version`
- [databend-meta / databend-meta-version](13-databend-meta-version.md) · `dev-dependencies` · `crates/common/version`

### Manifests that reference this package

- [databend-meta / databend-meta-benchmark](03-databend-meta-benchmark.md) · `dependencies` · `crates/client/client`
- [databend-meta / databend-meta-compat-new](29-databend-meta-compat-new.md) · `dependencies` · `../../../client/client`
- [databend-meta / databend-meta-grpc-types](15-databend-meta-grpc-types.md) · `dev-dependencies` · `crates/client/client`
- [databend-meta / databend-meta-kvapi-tests](07-databend-meta-kvapi-tests.md) · `dev-dependencies` · `crates/client/client`
- [databend-meta / databend-meta](21-databend-meta.md) · `dev-dependencies` · `crates/client/client`

## Source coverage

This directory contains 22 tracked paths outside nested package directories. The index found declarations in 21. The following files have the most matches. Counts include fields and test helpers.

- `crates/client/client/src/message.rs` · 48 matches
- `crates/client/client/src/grpc_client.rs` · 47 matches
- `crates/client/client/src/grpc_action.rs` · 42 matches
- `crates/client/client/src/established_client.rs` · 36 matches

## Read the implementation

Source `databend-meta/crates/client/client/src/lib.rs:21`

```rs
pub extern crate databend_meta_client_types as types;
pub extern crate databend_meta_kvapi as kvapi;
pub extern crate databend_meta_kvapi_test_suite as kvapi_test_suite;
pub extern crate databend_meta_runtime_api as runtime_api;
```

Source `databend-meta/crates/client/client/src/lib.rs:25`

```rs
pub extern crate databend_meta_version as version;

mod channel_manager;
mod client_conf;
```

Source `databend-meta/crates/client/client/src/lib.rs:29`

```rs
mod client_handle;
pub mod endpoints;
pub mod errors;
pub(crate) mod established_client;
```

## Verification

Start with `crates/client/client/tests/it/cargo_metadata.rs`, `crates/client/client/tests/it/grpc_client.rs`, `crates/client/client/tests/it/grpc_server.rs`, `crates/client/client/tests/it/main.rs`.

**Change impact.** Check the contract in `databend-meta-benchmark` when changing `databend-meta-client`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](06-databend-meta-kvapi-test-suite.md)
