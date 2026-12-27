# databend-common-ast-visit-derive

Walk and WalkMut derive macros for databend-common-ast

Source `databend/src/query/ast/visit_derive/Cargo.toml:1`. This page covers `src/query/ast/visit_derive` at `7b08e8480d1c`.

## Where the code lives

`src/query/ast/visit_derive/src/lib.rs`.

Selected declarations and module names in source order include `derive_walk`, `derive_walk_mut`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/ast/visit_derive"] --> N2["Cargo.toml"] --> N3["databend-common-ast-visit-derive"]
```

## Dependency boundary

Other manifests here that declare this name include `databend-common-ast`.

Declared dependencies include `proc-macro2`, `quote`, `syn`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-ast"] --> N1["databend-common-ast-visit-derive"] --> N2["proc-macro2"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Manifests that reference this package

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast/visit_derive`

## Source coverage

This directory contains 2 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `src/query/ast/visit_derive/src/lib.rs` · 9 matches

## Read the implementation

Source `databend/src/query/ast/visit_derive/src/lib.rs:15`

```rs
use proc_macro::TokenStream;
use proc_macro2::TokenStream as TokenStream2;
use quote::ToTokens;
use quote::format_ident;
```

Source `databend/src/query/ast/visit_derive/src/lib.rs:19`

```rs
use quote::quote;
use syn::Data;
use syn::DataEnum;
use syn::DataStruct;
```

Source `databend/src/query/ast/visit_derive/src/lib.rs:23`

```rs
use syn::DeriveInput;
use syn::Error;
use syn::Field;
use syn::Fields;
```

## Verification

**Change impact.** Check the contract in `databend-common-ast` when changing `databend-common-ast-visit-derive`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](73-databend-common-component.md)
