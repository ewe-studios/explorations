# databend-storages-common-table-meta

Provides shared storage support for table meta. Compare the importing engines below before attributing that behavior to Iceberg.

Source `databend/src/query/storages/common/table_meta/Cargo.toml:1`. This page covers `src/query/storages/common/table_meta` at `7b08e8480d1c`.

## Where the code lives

`src/query/storages/common/table_meta/src/lib.rs`, `src/query/storages/common/table_meta/src/table_id_ranges.rs`, `src/query/storages/common/table_meta/src/meta/mod.rs`, `src/query/storages/common/table_meta/src/table/mod.rs`, `src/query/storages/common/table_meta/src/meta/utils.rs`, `src/query/storages/common/table_meta/src/meta/format.rs`.

Selected declarations and module names in source order include `meta`, `readers`, `table`, `table_id_ranges`, `is_temp_table_id`, `column_oriented_segment`, `compression`, `format`, `column_sum`, `current`, `histogram_serde`, `statistics`, `utils`, `v0`, `versions`, `testing`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/storages/common/table_meta"] --> N2["Cargo.toml"] --> N3["databend-storages-common-table-meta"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-column`, `databend-common-datavalues`, `databend-common-exception`, `databend-common-expression`, `databend-common-frozen-api`, `databend-common-io`, `databend-common-meta-app`, `databend-common-statistics`, `databend-common-storage`, `databend-common-vector`.

Other manifests here that declare this name include `databend-binaries`, `databend-common-catalog`, `databend-common-component`, `databend-enterprise-query`, `databend-query`, `databend-common-sql`, `databend-common-sql-test-support`, `databend-common-storages-basic`, `databend-storages-common-blocks`, `databend-storages-common-cache`, `databend-storages-common-index`, `databend-storages-common-pruner`, `databend-storages-common-session`, `databend-common-storages-factory`, `databend-common-storages-fuse`, `databend-common-storages-iceberg`, `databend-common-storages-orc`, `databend-common-storages-paimon`, `databend-common-storages-parquet`, `databend-common-storages-stage`, `databend-common-storages-stream`, `databend-common-storages-system`.

Declared dependencies include `arrow`, `bincode_v1`, `bytes`, `chrono`, `databend-common-base`, `databend-common-column`, `databend-common-datavalues`, `databend-common-exception`, `databend-common-expression`, `databend-common-frozen-api`, `databend-common-io`, `databend-common-meta-app`, `databend-common-statistics`, `databend-common-storage`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-binaries"] --> N1["databend-storages-common-table-meta"] --> N2["arrow"]
```

## Read the implementation

Source `databend/src/query/storages/common/table_meta/src/lib.rs:18`

```rs
pub mod meta;
pub mod readers;
pub mod table;
pub mod table_id_ranges;
```

Source `databend/src/query/storages/common/table_meta/src/table_id_ranges.rs:16`

```rs
pub const SYS_DB_ID_BEGIN: u64 = 1 << 62;
// min id for system tables (inclusive)
pub const SYS_TBL_ID_BEGIN: u64 = 1 << 62;
// max id for system tables (exclusive)
```

Source `databend/src/query/storages/common/table_meta/src/meta/mod.rs:17`

```rs
pub mod column_oriented_segment;
mod column_sum;
pub mod compression;
mod current;
```

## Verification

**Change impact.** Check the contract in `databend-binaries` when changing `databend-storages-common-table-meta`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](96-databend-functions-scalar-arithmetic.md)
