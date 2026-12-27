# databend-common-protos

Holds protocol definitions used across engine components.

Source `databend/src/meta/protos/Cargo.toml:1`. This page covers `src/meta/protos` at `7b08e8480d1c`.

## Where the code lives

`src/meta/protos/src/lib.rs`, `src/meta/protos/build.rs`.

Selected declarations and module names in source order include `pb`, `prost`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/meta/protos"] --> N2["Cargo.toml"] --> N3["databend-common-protos"]
```

## Dependency boundary

Other manifests here that declare this name include `databend-common-proto-conv`, `databend-common-meta-schema-api-test-suite`.

Declared dependencies include `num-derive`, `num-traits`, `prost`, `tonic`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-proto-conv"] --> N1["databend-common-protos"] --> N2["num-derive"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Manifests that reference this package

- [databend / databend-common-meta-schema-api-test-suite](44-databend-common-meta-schema-api-test-suite.md) · `dependencies` · `src/meta/protos`
- [databend / databend-common-proto-conv](41-databend-common-proto-conv.md) · `dependencies` · `src/meta/protos`

## Source coverage

This directory contains 40 tracked paths outside nested package directories. The index found declarations in 38. The following files have the most matches. Counts include fields and test helpers.

- `src/meta/protos/proto/datatype.proto` · 24 matches
- `src/meta/protos/proto/config.proto` · 16 matches
- `src/meta/protos/proto/file_format.proto` · 15 matches
- `src/meta/protos/proto/table.proto` · 12 matches

## Read the implementation

Source `databend/src/meta/protos/src/lib.rs:20`

```rs
pub mod pb {
    // databend_proto is proto package name.
    tonic::include_proto!("databend_proto");
}
```

Source `databend/src/meta/protos/build.rs:19`

```rs
use std::env;
use std::fs;
use std::io::Error;
use std::io::Result;
```

Source `databend/src/meta/protos/build.rs:23`

```rs
use std::path::Path;
use std::process::Command;

use semver::Version;
```

## Verification

Start with `src/meta/protos/tests/it/main.rs`.

**Change impact.** Check the contract in `databend-common-proto-conv` when changing `databend-common-protos`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](43-databend-meta-runtime.md)
