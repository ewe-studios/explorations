# databend-meta-kvapi-test-suite

Defines the kvapi test suite contract for the metadata service. Check client and server expectations together.

Source `databend-meta/crates/client/kvapi-test-suite/Cargo.toml:1`. This page covers `crates/client/kvapi-test-suite` at `84ad247d07af`.

## Where the code lives

`crates/client/kvapi-test-suite/src/lib.rs`, `crates/client/kvapi-test-suite/src/kvapi_test_suite.rs`.

Selected declarations and module names in source order include `kvapi_test_suite`, `TestSuite`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/client/kvapi-test-suite"] --> N2["Cargo.toml"] --> N3["databend-meta-kvapi-test-suite"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta-client-types`, `databend-meta-kvapi`.

Other manifests here that declare this name include `databend-meta-client`.

Declared dependencies include `anyhow`, `databend-meta-client-types`, `databend-meta-kvapi`, `display-more`, `fastrace`, `futures-util`, `log`, `state-machine-api`, `tokio`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-client"] --> N1["databend-meta-kvapi-test-suite"] --> N2["anyhow"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend-meta / databend-meta-client-types](09-databend-meta-client-types.md) · `dependencies` · `crates/client/types`
- [databend-meta / databend-meta-kvapi](08-databend-meta-kvapi.md) · `dependencies` · `crates/client/kvapi`

### Manifests that reference this package

- [databend-meta / databend-meta-client](05-databend-meta-client.md) · `dependencies` · `crates/client/kvapi-test-suite`
- [databend-meta / databend-meta-kvapi-tests](07-databend-meta-kvapi-tests.md) · `dev-dependencies` · `crates/client/kvapi-test-suite`

## Source coverage

This directory contains 3 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `crates/client/kvapi-test-suite/src/kvapi_test_suite.rs` · 36 matches
- `crates/client/kvapi-test-suite/src/lib.rs` · 1 matches

## Read the implementation

Source `databend-meta/crates/client/kvapi-test-suite/src/lib.rs:17`

```rs
pub extern crate databend_meta_client_types as types;

mod kvapi_test_suite;
pub use kvapi_test_suite::TestSuite;
```

Source `databend-meta/crates/client/kvapi-test-suite/src/kvapi_test_suite.rs:15`

```rs
use std::time::Duration;
use std::time::SystemTime;

use databend_meta_kvapi as kvapi;
```

Source `databend-meta/crates/client/kvapi-test-suite/src/kvapi_test_suite.rs:19`

```rs
use databend_meta_kvapi::KvApiExt;
use databend_meta_kvapi::ListOptions;
use display_more::DisplayOptionExt;
use display_more::DisplaySliceExt;
```

## Verification

**Change impact.** Check the contract in `databend-meta-client` when changing `databend-meta-kvapi-test-suite`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](07-databend-meta-kvapi-tests.md)
