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
