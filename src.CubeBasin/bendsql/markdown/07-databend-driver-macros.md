# databend-driver-macros

Macros for Databend Driver

Source `bendsql/macros/Cargo.toml:1`. This page covers `macros` at `e01f9b1a7e28`.

## Where the code lives

`macros/src/lib.rs`, `macros/src/row.rs`.

Selected declarations and module names in source order include `derive_from_row`, `derive_to_row`.


```mermaid
flowchart TD
    N0["bendsql source tree"] --> N1["macros"] --> N2["Cargo.toml"] --> N3["databend-driver-macros"]
```

## Dependency boundary

Other manifests here that declare this name include `databend-driver`.

Declared dependencies include `quote`, `syn`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-driver"] --> N1["databend-driver-macros"] --> N2["quote"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Manifests that reference this package

- [bendsql / databend-driver](05-databend-driver.md) · `dependencies` · `macros`

## Source coverage

This directory contains 3 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `macros/src/row.rs` · 11 matches
- `macros/src/lib.rs` · 3 matches

## Read the implementation

Source `bendsql/macros/src/lib.rs:15`

```rs
use proc_macro::TokenStream;

mod row;
```

Source `bendsql/macros/src/row.rs:21`

```rs
use proc_macro::TokenStream;
use quote::{quote, quote_spanned};
use syn::ext::IdentExt;
use syn::{spanned::Spanned, Data, DeriveInput, Field, Fields, LitStr};
```

Source `bendsql/macros/src/lib.rs:21`

```rs
pub fn derive_from_row(input: TokenStream) -> TokenStream {
    row::derive_from_row(input)
}
```

## Verification

**Change impact.** Check the contract in `databend-driver` when changing `databend-driver-macros`. A package test can pass while its caller still expects the earlier interface.

## Continue

[bendsql](00-overview.md) · [Local index](README.md) · [Next chapter](08-databend-driver-core.md)
