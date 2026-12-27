# databend-common-io

Provides input and output utilities used below the query layer.

Source `databend/src/common/io/Cargo.toml:1`. This page covers `src/common/io` at `7b08e8480d1c`.

## Where the code lives

`src/common/io/src/lib.rs`, `src/common/io/src/wkb.rs`, `src/common/io/src/bitmap.rs`, `src/common/io/src/escape.rs`, `src/common/io/src/number.rs`, `src/common/io/src/decimal.rs`.

Selected declarations and module names in source order include `constants`, `datetime`, `number`, `prelude`, `bitmap`, `cursor_ext`, `geography`, `geometry`, `interval`, `wkb`, `decimal`, `escape`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/common/io"] --> N2["Cargo.toml"] --> N3["databend-common-io"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-exception`, `databend-common-timezone`.

Other manifests here that declare this name include `databend-common-meta-app`, `databend-common-proto-conv`, `databend-common-catalog`, `databend-common-expression`, `databend-common-formats`, `databend-common-functions`, `databend-functions-scalar-geo`, `databend-query`, `databend-common-settings`, `databend-common-sql`, `databend-common-sql-test-support`, `databend-storages-common-index`, `databend-storages-common-table-meta`, `databend-common-storages-fuse`, `databend-common-storages-stage`.

Declared dependencies include `base64`, `bincode`, `borsh`, `bytes`, `chrono`, `chrono-tz`, `databend-common-base`, `databend-common-exception`, `databend-common-timezone`, `enquote`, `enumflags2`, `ethnum`, `geo`, `geohash`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-meta-app"] --> N1["databend-common-io"] --> N2["base64"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-timezone](28-databend-common-timezone.md) · `dependencies` · `src/common/timezone`

### Manifests that reference this package

- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/common/io`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/common/io`
- [databend / databend-common-formats](56-databend-common-formats.md) · `dependencies` · `src/common/io`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/common/io`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/common/io`
- [databend / databend-common-proto-conv](41-databend-common-proto-conv.md) · `dependencies` · `src/common/io`
- [databend / databend-common-settings](63-databend-common-settings.md) · `dependencies` · `src/common/io`
- [databend / databend-common-sql-test-support](76-databend-common-sql-test-support.md) · `dependencies` · `src/common/io`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/common/io`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/common/io`
- [databend / databend-common-storages-stage](85-databend-common-storages-stage.md) · `dependencies` · `src/common/io`
- [databend / databend-functions-scalar-geo](98-databend-functions-scalar-geo.md) · `dependencies` · `src/common/io`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/common/io`
- [databend / databend-storages-common-index](90-databend-storages-common-index.md) · `dependencies` · `src/common/io`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/common/io`

## Source coverage

This directory contains 40 tracked paths outside nested package directories. The index found declarations in 38. The following files have the most matches. Counts include fields and test helpers.

- `src/common/io/src/bitmap.rs` · 141 matches
- `src/common/io/src/number.rs` · 130 matches
- `src/common/io/src/bitmap/reader.rs` · 102 matches
- `src/common/io/src/geometry.rs` · 80 matches

## Read the implementation

Source `databend/src/common/io/src/lib.rs:22`

```rs
pub mod constants;
pub mod datetime;
pub mod number;
pub mod prelude;
```

Source `databend/src/common/io/src/lib.rs:27`

```rs
mod binary_read;
mod binary_write;

mod bincode_serialization;
```

Source `databend/src/common/io/src/lib.rs:31`

```rs
pub mod bitmap;
mod borsh_serialization;
pub mod cursor_ext;
mod decimal;
```

## Verification

Start with `src/common/io/tests/it/binary_read.rs`, `src/common/io/tests/it/binary_write.rs`, `src/common/io/tests/it/bincode_serialization.rs`, `src/common/io/tests/it/borsh_serialization.rs`.

**Change impact.** Check the contract in `databend-common-meta-app` when changing `databend-common-io`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](24-databend-common-license.md)
