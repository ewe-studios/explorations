# databend-driver

Databend Driver for Rust

Source `bendsql/driver/Cargo.toml:1`. This page covers `driver` at `e01f9b1a7e28`.

## Where the code lives

`driver/src/lib.rs`, `driver/src/conn.rs`, `driver/src/stage.rs`, `driver/src/client.rs`, `driver/src/params.rs`, `driver/src/iterator.rs`.

Selected declarations and module names in source order include `client`, `conn`, `iterator`, `params`, `databend_client`, `databend_driver_core`, `databend_driver_macros`, `_macro_internal`, `ConnectionInfo`, `Reader`.


```mermaid
flowchart TD
    N0["bendsql source tree"] --> N1["driver"] --> N2["Cargo.toml"] --> N3["databend-driver"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-client`, `databend-driver-core`, `databend-driver-macros`.

Other manifests here that declare this name include `databend-nodejs`, `databend-python`, `bendsql`.

Declared dependencies include `chrono`, `chrono-tz`, `databend-client`, `databend-driver-core`, `databend-driver-macros`, `tokio-stream`, `futures-core`, `csv`, `databend-common-ast`, `derive-visitor`, `glob`, `log`, `once_cell`, `serde_json`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-nodejs"] --> N1["databend-driver"] --> N2["chrono"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [bendsql / databend-client](04-databend-client.md) · `dependencies` · `core`
- [bendsql / databend-driver-core](08-databend-driver-core.md) · `dependencies` · `sql`
- [bendsql / databend-driver-macros](07-databend-driver-macros.md) · `dependencies` · `macros`

### Manifests that reference this package

- [bendsql / bendsql](03-bendsql.md) · `dependencies` · `driver`
- [bendsql / databend-nodejs](09-databend-nodejs.md) · `dependencies` · `driver`
- [bendsql / databend-python](11-databend-python.md) · `dependencies` · `driver`

## Source coverage

This directory contains 22 tracked paths outside nested package directories. The index found declarations in 19. The following files have the most matches. Counts include fields and test helpers.

- `driver/src/client.rs` · 59 matches
- `driver/tests/driver/orm.rs` · 41 matches
- `driver/src/rest_api.rs` · 40 matches
- `driver/src/params.rs` · 36 matches

## Read the implementation

Source `bendsql/driver/src/lib.rs:15`

```rs
mod client;
mod conn;
mod iterator;
mod params;
```

Source `bendsql/driver/src/conn.rs:15`

```rs
use tokio::io::AsyncRead;
use tokio_stream::StreamExt;

use crate::rest_api::RestAPIConnection;
```

Source `bendsql/driver/src/lib.rs:19`

```rs
mod placeholder;
mod rest_api;
mod stage;
```

## Verification

Start with `driver/tests/driver/common/mod.rs`, `driver/tests/driver/connection.rs`, `driver/tests/driver/data/books.csv`, `driver/tests/driver/load.rs`.

**Change impact.** Check the contract in `databend-nodejs` when changing `databend-driver`. A package test can pass while its caller still expects the earlier interface.

## Continue

[bendsql](00-overview.md) · [Local index](README.md) · [Next chapter](06-frontend.md)
