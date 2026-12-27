# databend-common-storages-stage

Implements the stage storage module. Check the selected table engine before using this path to explain a query.

Source `databend/src/query/storages/stage/Cargo.toml:1`. This page covers `src/query/storages/stage` at `7b08e8480d1c`.

## Where the code lives

`src/query/storages/stage/src/lib.rs`, `src/query/storages/stage/src/avro_utils.rs`, `src/query/storages/stage/src/compression.rs`, `src/query/storages/stage/src/stage_table.rs`, `src/query/storages/stage/src/infer_schema.rs`, `src/query/storages/stage/src/streaming_load.rs`.

Selected declarations and module names in source order include `append`, `compression`, `infer_schema`, `read`, `stage_table`, `streaming_load`, `get_compression_with_path`, `StageTable`, `InferSchemaPartInfo`, `build_streaming_load_pipeline`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/storages/stage"] --> N2["Cargo.toml"] --> N3["databend-common-storages-stage"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-base`, `databend-common-catalog`, `databend-common-column`, `databend-common-compress`, `databend-common-exception`, `databend-common-expression`, `databend-common-formats`, `databend-common-functions`, `databend-common-io`, `databend-common-meta-app`, `databend-common-pipeline`, `databend-common-pipeline-transforms`, `databend-common-settings`, `databend-common-storage`, `databend-common-storages-orc`, `databend-common-storages-parquet`, `databend-storages-common-stage`, `databend-storages-common-table-meta`.

Other manifests here that declare this name include `databend-query-storage-stage-support`.

Declared dependencies include `apache-avro`, `arrow-array`, `arrow-ipc`, `arrow-schema`, `async-backtrace`, `async-trait`, `bstr`, `chrono`, `csv-core`, `databend-common-ast`, `databend-common-base`, `databend-common-catalog`, `databend-common-column`, `databend-common-compress`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-query-storage-stage-support"] --> N1["databend-common-storages-stage"] --> N2["apache-avro"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-column](16-databend-common-column.md) · `dependencies` · `src/common/column`
- [databend / databend-common-compress](17-databend-common-compress.md) · `dependencies` · `src/common/compress`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-formats](56-databend-common-formats.md) · `dependencies` · `src/query/formats`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/query/functions`
- [databend / databend-common-io](23-databend-common-io.md) · `dependencies` · `src/common/io`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-pipeline-transforms](75-databend-common-pipeline-transforms.md) · `dependencies` · `src/query/pipeline/transforms`
- [databend / databend-common-pipeline](59-databend-common-pipeline.md) · `dependencies` · `src/query/pipeline`
- [databend / databend-common-settings](63-databend-common-settings.md) · `dependencies` · `src/query/settings`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/common/storage`
- [databend / databend-common-storages-orc](82-databend-common-storages-orc.md) · `dependencies` · `src/query/storages/orc`
- [databend / databend-common-storages-parquet](84-databend-common-storages-parquet.md) · `dependencies` · `src/query/storages/parquet`
- [databend / databend-storages-common-stage](94-databend-storages-common-stage.md) · `dependencies` · `src/query/storages/common/stage`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/storages/common/table_meta`

### Manifests that reference this package

- [databend / databend-query-storage-stage-support](65-databend-query-storage-stage-support.md) · `dependencies` · `src/query/storages/stage`

## Source coverage

This directory contains 76 tracked paths outside nested package directories. The index found declarations in 75. The following files have the most matches. Counts include fields and test helpers.

- `src/query/storages/stage/src/append/avro_file/writer_processor.rs` · 52 matches
- `src/query/storages/stage/src/read/row_based/processors/ordered.rs` · 50 matches
- `src/query/storages/stage/src/read/row_based/batch.rs` · 48 matches
- `src/query/storages/stage/src/read/row_based/processors/decompressor.rs` · 41 matches

## Read the implementation

Source `databend/src/query/storages/stage/src/lib.rs:26`

```rs
mod append;
mod avro_utils;
mod compression;
mod infer_schema;
```

Source `databend/src/query/storages/stage/src/avro_utils.rs:15`

```rs
use std::collections::HashSet;

pub(crate) fn avro_tuple_field_names(fields_name: &[String]) -> Vec<String> {
    let mut used = HashSet::with_capacity(fields_name.len());
```

Source `databend/src/query/storages/stage/src/compression.rs:15`

```rs
use databend_common_compress::CompressAlgorithm;
use databend_common_exception::ErrorCode;
use databend_common_meta_app::principal::StageFileCompression;
```

## Verification

**Change impact.** Check the contract in `databend-query-storage-stage-support` when changing `databend-common-storages-stage`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](86-databend-common-storages-stream.md)
