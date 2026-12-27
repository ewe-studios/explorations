# databend-driver-core

Core components for Databend Driver

Source `bendsql/sql/Cargo.toml:1`. This page covers `sql` at `e01f9b1a7e28`.

## Where the code lives

`sql/src/lib.rs`, `sql/src/rows.rs`, `sql/src/error.rs`, `sql/src/value/mod.rs`, `sql/src/value/base.rs`, `sql/src/value/convert.rs`.

Selected declarations and module names in source order include `error`, `rows`, `value`, `_macro_internal`, `RowWithStats`, `ServerStats`, `Row`, `Rows`, `decode_field`, `databend_client`, `Error`, `from_row_error`, `Result`.


```mermaid
flowchart TD
    N0["bendsql source tree"] --> N1["sql"] --> N2["Cargo.toml"] --> N3["databend-driver-core"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-client`.

Other manifests here that declare this name include `databend-nodejs`, `databend-python`, `databend-driver`.

Declared dependencies include `arrow`, `arrow-array`, `arrow-schema`, `base64`, `chrono`, `chrono-tz`, `ethnum`, `databend-client`, `jsonb`, `glob`, `hex`, `itertools`, `lexical-core`, `memchr`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-nodejs"] --> N1["databend-driver-core"] --> N2["arrow"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [bendsql / databend-client](04-databend-client.md) · `dependencies` · `core`

### Manifests that reference this package

- [bendsql / databend-driver](05-databend-driver.md) · `dependencies` · `sql`
- [bendsql / databend-nodejs](09-databend-nodejs.md) · `dependencies` · `sql`
- [bendsql / databend-python](11-databend-python.md) · `dependencies` · `sql`

## Source coverage

This directory contains 19 tracked paths outside nested package directories. The index found declarations in 18. The following files have the most matches. Counts include fields and test helpers.

- `sql/src/value/convert.rs` · 65 matches
- `sql/src/value/string_decoder.rs` · 54 matches
- `sql/src/value/base.rs` · 46 matches
- `sql/src/rows.rs` · 46 matches

## Read the implementation

Source `bendsql/sql/src/lib.rs:15`

```rs
mod cursor_ext;
pub mod error;
pub mod rows;
pub mod value;
```

Source `bendsql/sql/src/rows.rs:15`

```rs
use serde::Deserialize;

use crate::error::{conversion_cause, Error, FromValueError, Result};
use crate::value::Value;
```

Source `bendsql/sql/src/lib.rs:21`

```rs
pub mod _macro_internal {
    pub use crate::error::{Error, Result};
    pub use crate::rows::decode_field;
    pub use crate::value::GeoValue;
```

## Verification

**Change impact.** Check the contract in `databend-nodejs` when changing `databend-driver-core`. A package test can pass while its caller still expects the earlier interface.

## Continue

[bendsql](00-overview.md) · [Local index](README.md) · [Next chapter](09-databend-nodejs.md)
