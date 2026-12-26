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
