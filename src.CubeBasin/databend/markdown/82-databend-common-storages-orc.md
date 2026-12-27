# databend-common-storages-orc

Implements the orc storage module. Check the selected table engine before using this path to explain a query.

Source `databend/src/query/storages/orc/Cargo.toml:1`. This page covers `src/query/storages/orc` at `7b08e8480d1c`.

## Where the code lives

`src/query/storages/orc/src/lib.rs`, `src/query/storages/orc/src/strip.rs`, `src/query/storages/orc/src/table.rs`, `src/query/storages/orc/src/utils.rs`, `src/query/storages/orc/src/read_pipeline.rs`, `src/query/storages/orc/src/read_partition.rs`.

Selected declarations and module names in source order include `copy_into_table`, `processors`, `table`, `StripeInMemory`, `OrcTable`, `map_orc_error`, `read_partitions_simple`, `HashableSchema`, `OrcChunkReader`, `read_full`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/storages/orc"] --> N2["Cargo.toml"] --> N3["databend-common-storages-orc"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-catalog`, `databend-common-exception`, `databend-common-expression`, `databend-common-functions`, `databend-common-meta-app`, `databend-common-pipeline`, `databend-common-pipeline-transforms`, `databend-common-storage`, `databend-storages-common-stage`, `databend-storages-common-table-meta`.

Other manifests here that declare this name include `databend-query`, `databend-common-storages-iceberg`, `databend-common-storages-stage`.

Declared dependencies include `databend-common-base`, `databend-common-catalog`, `databend-common-exception`, `databend-common-expression`, `databend-common-functions`, `databend-common-meta-app`, `databend-common-pipeline`, `databend-common-pipeline-transforms`, `databend-common-storage`, `databend-storages-common-stage`, `databend-storages-common-table-meta`, `arrow-array`, `arrow-schema`, `async-backtrace`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-query"] --> N1["databend-common-storages-orc"] --> N2["databend-common-base"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/query/functions`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-pipeline-transforms](75-databend-common-pipeline-transforms.md) · `dependencies` · `src/query/pipeline/transforms`
- [databend / databend-common-pipeline](59-databend-common-pipeline.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/storage`
- [databend / databend-storages-common-stage](94-databend-storages-common-stage.md) · `dependencies` · `src/query/storages/common/stage`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/storages/common/table_meta`

### Manifests that reference this package

- [databend / databend-common-storages-iceberg](80-databend-common-storages-iceberg.md) · `dependencies` · `src/query/storages/orc`
- [databend / databend-common-storages-stage](85-databend-common-storages-stage.md) · `dependencies` · `src/query/storages/orc`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/storages/orc`

## Source coverage

This directory contains 20 tracked paths outside nested package directories. The index found declarations in 19. The following files have the most matches. Counts include fields and test helpers.

- `src/query/storages/orc/src/processors/source.rs` · 25 matches
- `src/query/storages/orc/src/copy_into_table/processors/decoder.rs` · 21 matches
- `src/query/storages/orc/src/table.rs` · 20 matches
- `src/query/storages/orc/src/copy_into_table/processors/source.rs` · 11 matches

## Read the implementation

Source `databend/src/query/storages/orc/src/lib.rs:23`

```rs
mod chunk_reader_impl;
mod copy_into_table;
mod hashable_schema;
mod processors;
```

Source `databend/src/query/storages/orc/src/strip.rs:15`

```rs
use std::fmt::Debug;

use databend_common_expression::BlockMetaInfo;
use databend_common_expression::local_block_meta_serde;
```

Source `databend/src/query/storages/orc/src/table.rs:15`

```rs
use std::any::Any;
use std::sync::Arc;

use arrow_schema::Schema as ArrowSchema;
```

## Verification

**Change impact.** Check the contract in `databend-query` when changing `databend-common-storages-orc`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](83-databend-common-storages-paimon.md)
