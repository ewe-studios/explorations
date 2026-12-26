# databend-common-formats

Maps between external data formats and engine records.

Source `databend/src/query/formats/Cargo.toml:1`. This page covers `src/query/formats` at `7b08e8480d1c`.

## Where the code lives

`src/query/formats/src/lib.rs`, `src/query/formats/src/binary.rs`, `src/query/formats/src/delimiter.rs`, `src/query/formats/src/common_settings.rs`, `src/query/formats/src/file_format_type.rs`, `src/query/formats/src/field_decoder/mod.rs`.

Selected declarations and module names in source order include `field_encoder`, `output_format`, `delimiter`, `field_decoder`, `file_format_type`, `decode_binary`, `RecordDelimiter`, `InputCommonSettings`, `OutputCommonSettings`, `FileFormatTypeExt`, `get_output_format`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/formats"] --> N2["Cargo.toml"] --> N3["databend-common-formats"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-column`, `databend-common-exception`, `databend-common-expression`, `databend-common-io`, `databend-common-meta-app`.

Other manifests here that declare this name include `databend-query`, `databend-common-storages-stage`.

Declared dependencies include `databend-common-base`, `databend-common-column`, `databend-common-exception`, `databend-common-expression`, `databend-common-io`, `databend-common-meta-app`, `aho-corasick`, `async-trait`, `base64`, `bstr`, `chrono-tz`, `geozero`, `hex`, `jsonb`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-query"] --> N1["databend-common-formats"] --> N2["databend-common-base"]
```

## Read the implementation

Source `databend/src/query/formats/src/lib.rs:20`

```rs
mod binary;
mod common_settings;
mod delimiter;
mod field_decoder;
```

Source `databend/src/query/formats/src/binary.rs:15`

```rs
use base64::Engine as _;
use base64::engine::general_purpose;
use databend_common_exception::ErrorCode;
use databend_common_exception::Result;
```

Source `databend/src/query/formats/src/delimiter.rs:15`

```rs
use std::str::FromStr;

use databend_common_exception::ErrorCode;
use databend_common_exception::Result;
```

## Verification

**Change impact.** Check the contract in `databend-query` when changing `databend-common-formats`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](57-databend-common-functions.md)
