# databend-meta-kvapi

Defines the kvapi contract for the metadata service. Check client and server expectations together.

Source `databend-meta/crates/client/kvapi/Cargo.toml:1`. This page covers `crates/client/kvapi` at `84ad247d07af`.

## Where the code lives

`crates/client/kvapi/src/lib.rs`, `crates/client/kvapi/src/api.rs`, `crates/client/kvapi/src/key.rs`, `crates/client/kvapi/src/item.rs`, `crates/client/kvapi/src/pair.rs`, `crates/client/kvapi/src/value.rs`.

Selected declarations and module names in source order include `api`, `item`, `key`, `kv_api_ext`, `list_options`, `message`, `pair`, `structkey`, `value`, `value_with_name`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/client/kvapi"] --> N2["Cargo.toml"] --> N3["databend-meta-kvapi"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta-client-types`.

Other manifests here that declare this name include `databend-meta-client`, `databend-meta-kvapi-test-suite`.

Declared dependencies include `async-trait`, `databend-meta-client-types`, `display-more`, `futures-util`, `log`, `serde`, `structkey`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-client"] --> N1["databend-meta-kvapi"] --> N2["async-trait"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend-meta / databend-meta-client-types](09-databend-meta-client-types.md) · `dependencies` · `crates/client/types`

### Manifests that reference this package

- [databend-meta / databend-meta-client](05-databend-meta-client.md) · `dependencies` · `crates/client/kvapi`
- [databend-meta / databend-meta-kvapi-test-suite](06-databend-meta-kvapi-test-suite.md) · `dependencies` · `crates/client/kvapi`
- [databend-meta / databend-meta-kvapi-tests](07-databend-meta-kvapi-tests.md) · `dev-dependencies` · `crates/client/kvapi`
- [databend-meta / databend-meta](21-databend-meta.md) · `dev-dependencies` · `crates/client/kvapi`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 11. The following files have the most matches. Counts include fields and test helpers.

- `crates/client/kvapi/src/pair.rs` · 23 matches
- `crates/client/kvapi/src/message.rs` · 15 matches
- `crates/client/kvapi/src/api.rs` · 15 matches
- `crates/client/kvapi/src/lib.rs` · 10 matches

## Read the implementation

Source `databend-meta/crates/client/kvapi/src/lib.rs:17`

```rs
pub extern crate databend_meta_client_types as types;

mod api;
mod item;
```

Source `databend-meta/crates/client/kvapi/src/lib.rs:21`

```rs
mod key;
mod kv_api_ext;
mod list_options;
mod message;
```

Source `databend-meta/crates/client/kvapi/src/lib.rs:25`

```rs
mod pair;
mod value;
mod value_with_name;
```

## Verification

**Change impact.** Check the contract in `databend-meta-client` when changing `databend-meta-kvapi`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](09-databend-meta-client-types.md)
