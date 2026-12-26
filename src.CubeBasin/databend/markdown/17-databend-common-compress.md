# databend-common-compress

This mod provides compress support for BytesWrite and decompress support for BytesRead.

Source `databend/src/common/compress/Cargo.toml:1`. This page covers `src/common/compress` at `7b08e8480d1c`.

## Where the code lives

`src/common/compress/src/lib.rs`, `src/common/compress/src/decode.rs`, `src/common/compress/src/encode.rs`, `src/common/compress/src/compress_algorithms.rs`.

Selected declarations and module names in source order include `compress_algorithms`, `decode`, `encode`, `DecompressCodec`, `DecompressState`, `DecompressDecoder`, `DecompressReader`, `CompressCodec`, `CompressAlgorithm`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/common/compress"] --> N2["Cargo.toml"] --> N3["databend-common-compress"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-exception`.

Other manifests here that declare this name include `databend-query`, `databend-common-sql`, `databend-common-storages-stage`.

Declared dependencies include `bytes`, `compression-codecs`, `databend-common-exception`, `futures`, `log`, `pin-project`, `serde`, `zip`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-query"] --> N1["databend-common-compress"] --> N2["bytes"]
```

## Read the implementation

Source `databend/src/common/compress/src/lib.rs:17`

```rs
mod compress_algorithms;
mod decode;
mod encode;
```

Source `databend/src/common/compress/src/decode.rs:15`

```rs
use std::io::Cursor;
use std::io::Read;
use std::io::Result;
use std::pin::Pin;
```

Source `databend/src/common/compress/src/lib.rs:21`

```rs
pub use compress_algorithms::CompressAlgorithm;
pub use decode::DecompressCodec;
pub use decode::DecompressDecoder;
pub use decode::DecompressReader;
```

## Verification

Start with `src/common/compress/tests/data`.

**Change impact.** Check the contract in `databend-query` when changing `databend-common-compress`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](18-databend-common-exception.md)
