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
