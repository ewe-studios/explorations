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

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-column](16-databend-common-column.md) · `dependencies` · `src/common/column`
- [databend / databend-common-datavalues](52-databend-common-datavalues.md) · `dependencies` · `src/query/datavalues`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-frozen-api](19-databend-common-frozen-api.md) · `dependencies` · `src/common/frozen_api`
- [databend / databend-common-io](23-databend-common-io.md) · `dependencies` · `src/common/io`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-statistics](26-databend-common-statistics.md) · `dependencies` · `src/common/statistics`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-vector](30-databend-common-vector.md) · `dependencies` · `src/common/vector`

### Manifests that reference this package

- [databend / databend-binaries](07-databend-binaries.md) · `dependencies` · `src/query/storages/common/table_meta`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/storages/common/table_meta`
- [databend / databend-common-component](73-databend-common-component.md) · `dependencies` · `src/query/storages/common/table_meta`
- [databend / databend-common-sql-test-support](76-databend-common-sql-test-support.md) · `dependencies` · `src/query/storages/common/table_meta`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/storages/common/table_meta`
- [databend / databend-common-storages-basic](77-databend-common-storages-basic.md) · `dependencies` · `src/query/storages/common/table_meta`
- [databend / databend-common-storages-factory](78-databend-common-storages-factory.md) · `dependencies` · `src/query/storages/common/table_meta`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/query/storages/common/table_meta`
- [databend / databend-common-storages-iceberg](80-databend-common-storages-iceberg.md) · `dependencies` · `src/query/storages/common/table_meta`
- [databend / databend-common-storages-orc](82-databend-common-storages-orc.md) · `dependencies` · `src/query/storages/common/table_meta`
- [databend / databend-common-storages-paimon](83-databend-common-storages-paimon.md) · `dependencies` · `src/query/storages/common/table_meta`
- [databend / databend-common-storages-parquet](84-databend-common-storages-parquet.md) · `dependencies` · `src/query/storages/common/table_meta`
- [databend / databend-common-storages-stage](85-databend-common-storages-stage.md) · `dependencies` · `src/query/storages/common/table_meta`
- [databend / databend-common-storages-stream](86-databend-common-storages-stream.md) · `dependencies` · `src/query/storages/common/table_meta`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/query/storages/common/table_meta`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/query/storages/common/table_meta`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/storages/common/table_meta`
- [databend / databend-storages-common-blocks](88-databend-storages-common-blocks.md) · `dependencies` · `src/query/storages/common/table_meta`
- [databend / databend-storages-common-cache](89-databend-storages-common-cache.md) · `dependencies` · `src/query/storages/common/table_meta`
- [databend / databend-storages-common-index](90-databend-storages-common-index.md) · `dependencies` · `src/query/storages/common/table_meta`
- [databend / databend-storages-common-pruner](92-databend-storages-common-pruner.md) · `dependencies` · `src/query/storages/common/table_meta`
- [databend / databend-storages-common-session](93-databend-storages-common-session.md) · `dependencies` · `src/query/storages/common/table_meta`

## Source coverage

This directory contains 57 tracked paths outside nested package directories. The index found declarations in 55. The following files have the most matches. Counts include fields and test helpers.

- `src/query/storages/common/table_meta/src/meta/v2/segment.rs` · 157 matches
- `src/query/storages/common/table_meta/src/meta/v2/statistics.rs` · 124 matches
- `src/query/storages/common/table_meta/src/meta/statistics.rs` · 102 matches
- `src/query/storages/common/table_meta/src/table/table_keys.rs` · 81 matches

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
