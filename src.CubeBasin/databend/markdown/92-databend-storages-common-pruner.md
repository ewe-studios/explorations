# databend-storages-common-pruner

Provides shared storage support for pruner. Compare the importing engines below before attributing that behavior to Iceberg.

Source `databend/src/query/storages/common/pruner/Cargo.toml:1`. This page covers `src/query/storages/common/pruner` at `7b08e8480d1c`.

## Where the code lives

`src/query/storages/common/pruner/src/lib.rs`, `src/query/storages/common/pruner/src/block_meta.rs`, `src/query/storages/common/pruner/src/topn_pruner.rs`, `src/query/storages/common/pruner/src/range_pruner.rs`, `src/query/storages/common/pruner/src/limiter_pruner.rs`, `src/query/storages/common/pruner/src/partition_prunner.rs`.

Selected declarations and module names in source order include `partition_prunner`, `block_meta`, `databend_storages_common_index`, `internal_column_pruner`, `limiter_pruner`, `range_pruner`, `topn_pruner`, `virtual_segment_schema`, `IndexMatches`, `BlockMetaIndex`, `VirtualBlockMetaIndex`, `VirtualReadSlotId`, `VirtualReadSlot`, `VirtualFieldReadPlan`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/storages/common/pruner"] --> N2["Cargo.toml"] --> N3["databend-storages-common-pruner"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-catalog`, `databend-common-exception`, `databend-common-expression`, `databend-common-functions`, `databend-storages-common-index`, `databend-storages-common-table-meta`.

Other manifests here that declare this name include `databend-common-storages-fuse`, `databend-common-storages-parquet`.

Declared dependencies include `databend-common-catalog`, `databend-common-exception`, `databend-common-expression`, `databend-common-functions`, `databend-storages-common-index`, `databend-storages-common-table-meta`, `jsonb`, `log`, `serde`, `typetag`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-storages-fuse"] --> N1["databend-storages-common-pruner"] --> N2["databend-common-catalog"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/query/functions`
- [databend / databend-storages-common-index](90-databend-storages-common-index.md) · `dependencies` · `src/query/storages/common/index`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/storages/common/table_meta`

### Manifests that reference this package

- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/query/storages/common/pruner`
- [databend / databend-common-storages-parquet](84-databend-common-storages-parquet.md) · `dependencies` · `src/query/storages/common/pruner`
- [databend / databend-query](62-databend-query.md) · `dev-dependencies` · `src/query/storages/common/pruner`

## Source coverage

This directory contains 9 tracked paths outside nested package directories. The index found declarations in 8. The following files have the most matches. Counts include fields and test helpers.

- `src/query/storages/common/pruner/src/block_meta.rs` · 42 matches
- `src/query/storages/common/pruner/src/range_pruner.rs` · 26 matches
- `src/query/storages/common/pruner/src/virtual_segment_schema.rs` · 19 matches
- `src/query/storages/common/pruner/src/limiter_pruner.rs` · 15 matches

## Read the implementation

Source `databend/src/query/storages/common/pruner/src/lib.rs:17`

```rs
mod block_meta;
mod internal_column_pruner;
mod limiter_pruner;
pub mod partition_prunner;
```

Source `databend/src/query/storages/common/pruner/src/block_meta.rs:15`

```rs
use std::collections::BTreeMap;
use std::collections::HashMap;
use std::collections::HashSet;
use std::ops::Range;
```

Source `databend/src/query/storages/common/pruner/src/lib.rs:21`

```rs
mod range_pruner;
mod topn_pruner;
mod virtual_segment_schema;
```

## Verification

**Change impact.** Check the contract in `databend-common-storages-fuse` when changing `databend-storages-common-pruner`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](93-databend-storages-common-session.md)
