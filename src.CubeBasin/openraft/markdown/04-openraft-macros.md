# openraft-macros

Expands procedural macros used in Raft type and trait declarations.

Source `openraft/macros/Cargo.toml:1`. This page covers `macros` at `a327dcadfdf6`.

## Where the code lives

`macros/src/lib.rs`, `macros/src/since.rs`, `macros/src/utils.rs`, `macros/src/expand.rs`, `macros/src/variant_name.rs`.

Selected declarations and module names in source order include `add_async_trait`, `since`, `expand`, `variant_name`, `Since`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["macros"] --> N2["Cargo.toml"] --> N3["openraft-macros"]
```

## Dependency boundary

Other manifests here that declare this name include `openraft-legacy`, `openraft-membership`, `openraft`, `openraft-rt-compio`, `openraft-rt`.

Declared dependencies include `proc-macro2`, `quote`, `semver`, `syn`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["openraft-legacy"] --> N1["openraft-macros"] --> N2["proc-macro2"]
```

## Read the implementation

Source `openraft/macros/src/lib.rs:10`

```rs
mod expand;
mod since;
pub(crate) mod utils;
mod variant_name;
```

Source `openraft/macros/src/lib.rs:15`

```rs
use proc_macro::TokenStream;
use proc_macro2::Span;
use quote::quote;
use since::Since;
```

Source `openraft/macros/src/lib.rs:19`

```rs
use syn::Item;
use syn::ItemTrait;
use syn::ReturnType;
use syn::TraitItem;
```

## Verification

Start with `macros/tests/add_async_trait/fail/on_struct.rs`, `macros/tests/add_async_trait/fail/on_struct.stderr`, `macros/tests/expand/expand/arg_with_arrow.expanded.rs`, `macros/tests/expand/expand/arg_with_arrow.rs`.

**Change impact.** Check the contract in `openraft-legacy` when changing `openraft-macros`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](05-openraft-membership.md)
