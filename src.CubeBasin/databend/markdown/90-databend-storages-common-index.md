# databend-storages-common-index

Provides shared storage support for index. Compare the importing engines below before attributing that behavior to Iceberg.

Source `databend/src/query/storages/common/index/Cargo.toml:1`. This page covers `src/query/storages/common/index` at `7b08e8480d1c`.

## Where the code lives

`src/query/storages/common/index/src/lib.rs`, `src/query/storages/common/index/src/index.rs`, `src/query/storages/common/index/build.rs`, `src/query/storages/common/index/src/vector.rs`, `src/query/storages/common/index/src/bloom_index.rs`, `src/query/storages/common/index/src/range_index.rs`.

Selected declarations and module names in source order include `filters`, `bloom_index`, `eliminate_cast`, `hnsw_index`, `index`, `index_common`, `inverted_index`, `range_index`, `row_mapping`, `spatial_index`, `spatial_predicate`, `statistics_cast`, `vector`, `vector_bundle`, `vector_locality`, `virtual_column`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/storages/common/index"] --> N2["Cargo.toml"] --> N3["databend-storages-common-index"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-base`, `databend-common-column`, `databend-common-exception`, `databend-common-expression`, `databend-common-functions`, `databend-common-io`, `databend-common-vector`, `databend-storages-common-io`, `databend-storages-common-table-meta`.

Other manifests here that declare this name include `databend-enterprise-query`, `databend-query`, `databend-storages-common-cache`, `databend-storages-common-pruner`, `databend-common-storages-factory`, `databend-common-storages-fuse`.

Declared dependencies include `databend-common-ast`, `databend-common-base`, `databend-common-column`, `databend-common-exception`, `databend-common-expression`, `databend-common-functions`, `databend-common-io`, `databend-common-vector`, `databend-storages-common-io`, `databend-storages-common-table-meta`, `anyerror`, `arrow-buffer`, `arrow-ipc`, `arrow-schema`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-enterprise-query"] --> N1["databend-storages-common-index"] --> N2["databend-common-ast"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-column](16-databend-common-column.md) · `dependencies` · `src/common/column`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression-test-support](74-databend-common-expression-test-support.md) · `dev-dependencies` · `src/query/expression/test-support`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/query/functions`
- [databend / databend-common-io](23-databend-common-io.md) · `dependencies` · `src/common/io`
- [databend / databend-common-vector](30-databend-common-vector.md) · `dependencies` · `src/common/vector`
- [databend / databend-storages-common-io](91-databend-storages-common-io.md) · `dependencies` · `src/query/storages/common/io`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/storages/common/table_meta`

### Manifests that reference this package

- [databend / databend-common-storages-factory](78-databend-common-storages-factory.md) · `dependencies` · `src/query/storages/common/index`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/query/storages/common/index`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/query/storages/common/index`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/storages/common/index`
- [databend / databend-storages-common-cache](89-databend-storages-common-cache.md) · `dependencies` · `src/query/storages/common/index`
- [databend / databend-storages-common-pruner](92-databend-storages-common-pruner.md) · `dependencies` · `src/query/storages/common/index`

## Source coverage

This directory contains 103 tracked paths outside nested package directories. The index found declarations in 92. The following files have the most matches. Counts include fields and test helpers.

- `src/query/storages/common/index/src/bloom_index.rs` · 140 matches
- `src/query/storages/common/index/src/inverted_index/merge/sstable.rs` · 99 matches
- `src/query/storages/common/index/src/virtual_column.rs` · 95 matches
- `src/query/storages/common/index/src/filters/xor8/binary_fuse32_filter.rs` · 86 matches

## Read the implementation

Source `databend/src/query/storages/common/index/src/lib.rs:25`

```rs
mod bloom_index;
mod eliminate_cast;
pub mod filters;
mod hnsw_index;
```

Source `databend/src/query/storages/common/index/src/lib.rs:29`

```rs
mod index;
mod index_common;
mod inverted_index;
mod range_index;
```

Source `databend/src/query/storages/common/index/src/lib.rs:33`

```rs
mod row_mapping;
mod spatial_index;
mod spatial_predicate;
mod statistics_cast;
```

## Verification

Start with `src/query/storages/common/index/tests/inverted_index_alloc_failure.rs`, `src/query/storages/common/index/tests/it/bloom_pruner.rs`, `src/query/storages/common/index/tests/it/eliminate_cast.rs`, `src/query/storages/common/index/tests/it/main.rs`.

**Change impact.** Check the contract in `databend-enterprise-query` when changing `databend-storages-common-index`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](91-databend-storages-common-io.md)
