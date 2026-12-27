# databend-common-frozen-api

# Databend Frozen API Prevents accidental breaking changes to critical data structures through compile-time hash verification.

Source `databend/src/common/frozen_api/Cargo.toml:1`. This page covers `src/common/frozen_api` at `7b08e8480d1c`.

## Where the code lives

`src/common/frozen_api/src/lib.rs`.

Selected declarations and module names in source order include `frozen_api`, `derive_frozen_api`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/common/frozen_api"] --> N2["Cargo.toml"] --> N3["databend-common-frozen-api"]
```

## Dependency boundary

Other manifests here that declare this name include `databend-common-expression`, `databend-storages-common-table-meta`.

Declared dependencies include `hex`, `proc-macro2`, `quote`, `sha2`, `syn`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-expression"] --> N1["databend-common-frozen-api"] --> N2["hex"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Manifests that reference this package

- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/common/frozen_api`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/common/frozen_api`

## Source coverage

This directory contains 11 tracked paths outside nested package directories. The index found declarations in 7. The following files have the most matches. Counts include fields and test helpers.

- `src/common/frozen_api/tests/ui/pass_all_cases.rs` · 26 matches
- `src/common/frozen_api/tests/ui/errors/missing_derive.rs` · 10 matches
- `src/common/frozen_api/tests/ui/pass_transitive_update.rs` · 8 matches
- `src/common/frozen_api/tests/ui/errors/transitive_change.rs` · 8 matches

## Read the implementation

Source `databend/src/common/frozen_api/src/lib.rs:50`

```rs
use proc_macro::TokenStream;
use quote::ToTokens;
use quote::quote;
use sha2::Digest;
```

Source `databend/src/common/frozen_api/src/lib.rs:54`

```rs
use sha2::Sha256;
use syn::Data;
use syn::DeriveInput;
use syn::Fields;
```

Source `databend/src/common/frozen_api/src/lib.rs:58`

```rs
use syn::LitStr;
use syn::Type;
use syn::parse_macro_input;
```

## Verification

Start with `src/common/frozen_api/tests/ui/errors/hash_mismatch.rs`, `src/common/frozen_api/tests/ui/errors/hash_mismatch.stderr`, `src/common/frozen_api/tests/ui/errors/missing_derive.rs`, `src/common/frozen_api/tests/ui/errors/missing_derive.stderr`.

**Change impact.** Check the contract in `databend-common-expression` when changing `databend-common-frozen-api`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](20-databend-common-grpc.md)
