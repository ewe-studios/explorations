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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`

### Manifests that reference this package

- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/common/column`
- [databend / databend-common-formats](56-databend-common-formats.md) · `dependencies` · `src/common/column`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/common/column`
- [databend / databend-common-pipeline-transforms](75-databend-common-pipeline-transforms.md) · `dependencies` · `src/common/column`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/common/column`
- [databend / databend-common-storages-stage](85-databend-common-storages-stage.md) · `dependencies` · `src/common/column`
- [databend / databend-functions-scalar-datetime](102-databend-functions-scalar-datetime.md) · `dependencies` · `src/common/column`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/common/column`
- [databend / databend-storages-common-index](90-databend-storages-common-index.md) · `dependencies` · `src/common/column`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/common/column`

## Source coverage

This directory contains 59 tracked paths outside nested package directories. The index found declarations in 56. The following files have the most matches. Counts include fields and test helpers.

- `src/common/column/src/types/native.rs` · 97 matches
- `src/common/column/src/binview/mod.rs` · 87 matches
- `src/common/column/src/bitmap/immutable.rs` · 57 matches
- `src/common/column/src/bitmap/mutable.rs` · 54 matches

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
