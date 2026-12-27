# databend-common-storages-information-schema

Implements the information schema storage module. Check the selected table engine before using this path to explain a query.

Source `databend/src/query/storages/information_schema/Cargo.toml:1`. This page covers `src/query/storages/information_schema` at `7b08e8480d1c`.

## Where the code lives

`src/query/storages/information_schema/src/lib.rs`, `src/query/storages/information_schema/src/views_table.rs`, `src/query/storages/information_schema/src/tables_table.rs`, `src/query/storages/information_schema/src/columns_table.rs`, `src/query/storages/information_schema/src/keywords_table.rs`, `src/query/storages/information_schema/src/schemata_table.rs`.

Selected declarations and module names in source order include `character_sets_table`, `columns_table`, `key_column_usage_table`, `keywords_table`, `referential_constraints_table`, `schemata_table`, `statistics_table`, `tables_table`, `views_table`, `ViewsTable`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/storages/information_schema"] --> N2["Cargo.toml"] --> N3["databend-common-storages-information-schema"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-catalog`, `databend-common-meta-app`, `databend-common-storages-basic`, `databend-common-storages-system`.

Other manifests here that declare this name include `databend-query`.

Declared dependencies include `databend-common-ast`, `databend-common-catalog`, `databend-common-meta-app`, `databend-common-storages-basic`, `databend-common-storages-system`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-query"] --> N1["databend-common-storages-information-schema"] --> N2["databend-common-ast"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/catalog`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-storages-basic](77-databend-common-storages-basic.md) · `dependencies` · `src/query/storages/basic`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/query/storages/system`

### Manifests that reference this package

- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/storages/information_schema`

## Source coverage

This directory contains 11 tracked paths outside nested package directories. The index found declarations in 10. The following files have the most matches. Counts include fields and test helpers.

- `src/query/storages/information_schema/src/lib.rs` · 9 matches
- `src/query/storages/information_schema/src/character_sets_table.rs` · 3 matches
- `src/query/storages/information_schema/src/views_table.rs` · 2 matches
- `src/query/storages/information_schema/src/tables_table.rs` · 2 matches

## Read the implementation

Source `databend/src/query/storages/information_schema/src/lib.rs:15`

```rs
mod character_sets_table;
mod columns_table;
mod key_column_usage_table;
mod keywords_table;
```

Source `databend/src/query/storages/information_schema/src/views_table.rs:15`

```rs
use std::collections::BTreeMap;
use std::sync::Arc;

use databend_common_catalog::table::Table;
```

Source `databend/src/query/storages/information_schema/src/lib.rs:19`

```rs
mod referential_constraints_table;
mod schemata_table;
mod statistics_table;
mod tables_table;
```

## Verification

**Change impact.** Check the contract in `databend-query` when changing `databend-common-storages-information-schema`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](82-databend-common-storages-orc.md)
