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
