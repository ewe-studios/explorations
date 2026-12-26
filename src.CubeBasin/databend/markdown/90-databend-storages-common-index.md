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
