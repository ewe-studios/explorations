# databend-common-statistics

Represents statistics used to estimate query work.

Source `databend/src/common/statistics/Cargo.toml:1`. This page covers `src/common/statistics` at `7b08e8480d1c`.

## Where the code lives

`src/common/statistics/src/lib.rs`, `src/common/statistics/src/datum.rs`, `src/common/statistics/src/bounds.rs`, `src/common/statistics/src/histogram.rs`, `src/common/statistics/src/kll_sketch.rs`, `src/common/statistics/src/column_stat.rs`.

Selected declarations and module names in source order include `basic_column_statistics`, `bounds`, `column_stat`, `datum`, `histogram`, `histogram_builder`, `kll_sketch`, `stat_estimate`, `typed_histogram`, `F64`, `DatumKind`, `Datum`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/common/statistics"] --> N2["Cargo.toml"] --> N3["databend-common-statistics"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-exception`.

Other manifests here that declare this name include `databend-common-catalog`, `databend-common-expression`, `databend-common-functions`, `databend-query`, `databend-common-sql`, `databend-common-sql-test-support`, `databend-storages-common-table-meta`, `databend-common-storages-fuse`, `databend-common-storages-iceberg`, `databend-common-storages-parquet`.

Declared dependencies include `databend-common-base`, `databend-common-exception`, `serde`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-catalog"] --> N1["databend-common-statistics"] --> N2["databend-common-base"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`

### Manifests that reference this package

- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/common/statistics`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/common/statistics`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/common/statistics`
- [databend / databend-common-sql-test-support](76-databend-common-sql-test-support.md) · `dependencies` · `src/common/statistics`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/common/statistics`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/common/statistics`
- [databend / databend-common-storages-iceberg](80-databend-common-storages-iceberg.md) · `dependencies` · `src/common/statistics`
- [databend / databend-common-storages-parquet](84-databend-common-storages-parquet.md) · `dependencies` · `src/common/statistics`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/common/statistics`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/common/statistics`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 11. The following files have the most matches. Counts include fields and test helpers.

- `src/common/statistics/src/typed_histogram.rs` · 112 matches
- `src/common/statistics/src/histogram.rs` · 75 matches
- `src/common/statistics/src/kll_sketch.rs` · 61 matches
- `src/common/statistics/src/stat_estimate.rs` · 53 matches

## Read the implementation

Source `databend/src/common/statistics/src/lib.rs:15`

```rs
mod basic_column_statistics;
mod bounds;
mod column_stat;
mod datum;
```

Source `databend/src/common/statistics/src/datum.rs:15`

```rs
use std::fmt::Display;
use std::fmt::Formatter;

use databend_common_base::base::OrderedFloat;
```

Source `databend/src/common/statistics/src/lib.rs:19`

```rs
mod histogram;
mod histogram_builder;
mod kll_sketch;
mod stat_estimate;
```

## Verification

**Change impact.** Check the contract in `databend-common-catalog` when changing `databend-common-statistics`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](27-databend-common-storage.md)
