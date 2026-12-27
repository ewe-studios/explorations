# databend-storages-common-stage

Provides shared storage support for stage. Compare the importing engines below before attributing that behavior to Iceberg.

Source `databend/src/query/storages/common/stage/Cargo.toml:1`. This page covers `src/query/storages/common/stage` at `7b08e8480d1c`.

## Where the code lives

`src/query/storages/common/stage/src/lib.rs`, `src/query/storages/common/stage/src/write.rs`, `src/query/storages/common/stage/src/read/mod.rs`, `src/query/storages/common/stage/src/read/cast.rs`, `src/query/storages/common/stage/src/read/schema.rs`, `src/query/storages/common/stage/src/read/single_file_partition.rs`.

Selected declarations and module names in source order include `read`, `write`, `CopyIntoLocationInfo`, `cast`, `columnar`, `schema`, `single_file_partition`, `load_can_auto_cast_to`, `schema_date_time_to_int`, `SingleFilePartition`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/storages/common/stage"] --> N2["Cargo.toml"] --> N3["databend-storages-common-stage"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-catalog`, `databend-common-exception`, `databend-common-expression`, `databend-common-functions`, `databend-common-meta-app`.

Other manifests here that declare this name include `databend-query`, `databend-common-sql`, `databend-common-storages-iceberg`, `databend-common-storages-orc`, `databend-common-storages-parquet`, `databend-common-storages-stage`.

Declared dependencies include `arrow-array`, `chrono`, `chrono-tz`, `databend-common-ast`, `databend-common-catalog`, `databend-common-exception`, `databend-common-expression`, `databend-common-functions`, `databend-common-meta-app`, `serde`, `typetag`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-query"] --> N1["databend-storages-common-stage"] --> N2["arrow-array"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/query/functions`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`

### Manifests that reference this package

- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/storages/common/stage`
- [databend / databend-common-storages-iceberg](80-databend-common-storages-iceberg.md) · `dependencies` · `src/query/storages/common/stage`
- [databend / databend-common-storages-orc](82-databend-common-storages-orc.md) · `dependencies` · `src/query/storages/common/stage`
- [databend / databend-common-storages-parquet](84-databend-common-storages-parquet.md) · `dependencies` · `src/query/storages/common/stage`
- [databend / databend-common-storages-stage](85-databend-common-storages-stage.md) · `dependencies` · `src/query/storages/common/stage`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/storages/common/stage`

## Source coverage

This directory contains 11 tracked paths outside nested package directories. The index found declarations in 10. The following files have the most matches. Counts include fields and test helpers.

- `src/query/storages/common/stage/src/read/single_file_partition.rs` · 9 matches
- `src/query/storages/common/stage/src/write.rs` · 7 matches
- `src/query/storages/common/stage/src/read/columnar/projection.rs` · 7 matches
- `src/query/storages/common/stage/src/read/mod.rs` · 4 matches

## Read the implementation

Source `databend/src/query/storages/common/stage/src/lib.rs:19`

```rs
mod read;
mod write;

pub use read::SingleFilePartition;
```

Source `databend/src/query/storages/common/stage/src/write.rs:15`

```rs
use databend_common_ast::ast::CopyIntoLocationOptions;
use databend_common_expression::RemoteExpr;
use databend_common_meta_app::principal::StageInfo;
```

Source `databend/src/query/storages/common/stage/src/read/mod.rs:15`

```rs
mod columnar;
mod single_file_partition;

mod cast;
```

## Verification

**Change impact.** Check the contract in `databend-query` when changing `databend-storages-common-stage`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](95-databend-storages-common-table-meta.md)
