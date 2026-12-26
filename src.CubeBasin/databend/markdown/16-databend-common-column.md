# databend-common-column

Provides column representations for processing values in batches.

Source `databend/src/common/column/Cargo.toml:1`. This page covers `src/common/column` at `7b08e8480d1c`.

## Where the code lives

`src/common/column/src/lib.rs`, `src/common/column/src/types/index.rs`, `src/common/column/src/fmt.rs`, `src/common/column/src/error.rs`, `src/common/column/src/utils.rs`, `src/common/column/src/iterator.rs`.

Selected declarations and module names in source order include `binary`, `binview`, `bitmap`, `buffer`, `error`, `fmt`, `iterator`, `types`, `Index`, `IndexRange`, `write_vec`, `write_map`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/common/column"] --> N2["Cargo.toml"] --> N3["databend-common-column"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-exception`.

Other manifests here that declare this name include `databend-common-expression`, `databend-common-formats`, `databend-common-functions`, `databend-functions-scalar-datetime`, `databend-common-pipeline-transforms`, `databend-query`, `databend-storages-common-index`, `databend-storages-common-table-meta`, `databend-common-storages-fuse`, `databend-common-storages-stage`.

Declared dependencies include `borsh`, `databend-common-base`, `databend-common-exception`, `arrow-buffer`, `arrow-data`, `arrow-schema`, `bytemuck`, `chrono`, `either`, `ethnum`, `foreign_vec`, `hex`, `log`, `num-traits`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-expression"] --> N1["databend-common-column"] --> N2["borsh"]
```

## Read the implementation

Source `databend/src/common/column/src/lib.rs:22`

```rs
pub mod binary;
pub mod binview;
pub mod bitmap;
pub mod buffer;
```

Source `databend/src/common/column/src/types/index.rs:16`

```rs
use std::convert::TryFrom;
use std::iter::TrustedLen;

use super::NativeType;
```

Source `databend/src/common/column/src/fmt.rs:16`

```rs
use std::fmt::Result;
use std::fmt::Write;

use crate::bitmap::Bitmap;
```

## Verification

Start with `src/common/column/tests/it/binview/mod.rs`, `src/common/column/tests/it/bitmap/assign_ops.rs`, `src/common/column/tests/it/bitmap/bitmap_ops.rs`, `src/common/column/tests/it/bitmap/immutable.rs`.

**Change impact.** Check the contract in `databend-common-expression` when changing `databend-common-column`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](17-databend-common-compress.md)
