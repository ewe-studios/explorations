# databend-driver

Databend Driver Python Binding

Source `bendsql/bindings/python/pyproject.toml:1`. This page covers `bindings/python` at `e01f9b1a7e28`.

## Where the code lives

`bindings/python/src/lib.rs`, `bindings/python/src/types.rs`, `bindings/python/src/utils.rs`, `bindings/python/src/asyncio.rs`, `bindings/python/src/blocking.rs`, `bindings/python/src/exceptions.rs`.

Selected declarations and module names in source order include `Value`, `NumberValue`, `Row`, `RowIterator`, `Schema`, `Field`, `ConnectionInfo`, `ServerStats`, `DriverError`, `AsyncDatabendClient`, `AsyncDatabendConnection`.


```mermaid
flowchart TD
    N0["bendsql source tree"] --> N1["bindings/python"] --> N2["pyproject.toml"] --> N3["databend-driver"]
```

## Dependency boundary

Other manifests here that declare this name include `databend-nodejs`, `databend-python`, `bendsql`.



```mermaid
flowchart TD
    N0["databend-nodejs"] --> N1["databend-driver"]
```

## Source coverage

This directory contains 28 tracked paths outside nested package directories. The index found declarations in 17. The following files have the most matches. Counts include fields and test helpers.

- `bindings/python/src/types.rs` · 60 matches
- `bindings/python/package/databend_driver/local.py` · 58 matches
- `bindings/python/src/blocking.rs` · 48 matches
- `bindings/python/tests/blocking/steps/binding.py` · 32 matches

## Read the implementation

Source `bendsql/bindings/python/src/lib.rs:15`

```rs
mod async_runtime;
mod asyncio;
mod blocking;
mod exceptions;
```

Source `bendsql/bindings/python/src/types.rs:15`

```rs
use std::sync::Arc;

use crate::async_runtime::future_into_py;
#[cfg(feature = "cp38")]
```

Source `bendsql/bindings/python/src/lib.rs:19`

```rs
mod types;
mod utils;

use pyo3::prelude::*;
```

## Verification

Start with `bindings/python/tests/asyncio/binding.feature`, `bindings/python/tests/asyncio/steps/binding.py`, `bindings/python/tests/asyncio/test_shutdown.py`, `bindings/python/tests/blocking/binding.feature`.

**Change impact.** Check the contract in `databend-nodejs` when changing `databend-driver`. A package test can pass while its caller still expects the earlier interface.

## Continue

[bendsql](00-overview.md) · [Local index](README.md) · [Next chapter](13-databend-driver-lib-darwin-arm64.md)
