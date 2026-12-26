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
