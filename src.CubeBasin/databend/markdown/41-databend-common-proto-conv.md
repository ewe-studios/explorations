# databend-common-proto-conv

Provides conversion from and to protobuf defined meta data, which is used for transport.

Source `databend/src/meta/proto-conv/Cargo.toml:1`. This page covers `src/meta/proto-conv` at `7b08e8480d1c`.

## Where the code lives

`src/meta/proto-conv/src/lib.rs`, `src/meta/proto-conv/src/impls/index.rs`, `src/meta/proto-conv/src/util.rs`, `src/meta/proto-conv/src/error.rs`, `src/meta/proto-conv/src/traits.rs`, `src/meta/proto-conv/src/impls/id.rs`.

Selected declarations and module names in source order include `error`, `traits`, `util`, `reader_check_msg`, `missing`, `convert_field`, `Incompatible`, `FromToProto`, `FromToProtoEnum`, `ToProtoOptionExt`, `FromProtoOptionExt`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/meta/proto-conv"] --> N2["Cargo.toml"] --> N3["databend-common-proto-conv"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-expression`, `databend-common-io`, `databend-common-meta-app`, `databend-common-protos`.

Other manifests here that declare this name include `databend-common-meta-api`, `databend-common-meta-process`, `databend-common-meta-schema-api-test-suite`, `databend-common-management`.

Declared dependencies include `chrono`, `databend-base`, `databend-common-expression`, `databend-common-io`, `databend-common-meta-app`, `databend-common-protos`, `enumflags2`, `log`, `num`, `prost`, `thiserror`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-meta-api"] --> N1["databend-common-proto-conv"] --> N2["chrono"]
```

## Read the implementation

Source `databend/src/meta/proto-conv/src/lib.rs:62`

```rs
mod error;
mod impls;
mod traits;
mod util;
```

Source `databend/src/meta/proto-conv/src/impls/index.rs:18`

```rs
use chrono::DateTime;
use chrono::Utc;
use databend_common_meta_app::schema as mt;
use databend_common_protos::pb;
```

Source `databend/src/meta/proto-conv/src/util.rs:15`

```rs
use crate::Incompatible;

/// Describes metadata changes.
///
```

## Verification

Start with `src/meta/proto-conv/tests/it/common.rs`, `src/meta/proto-conv/tests/it/main.rs`, `src/meta/proto-conv/tests/it/proto_conv.rs`, `src/meta/proto-conv/tests/it/user_proto_conv.rs`.

**Change impact.** Check the contract in `databend-common-meta-api` when changing `databend-common-proto-conv`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](42-databend-common-protos.md)
