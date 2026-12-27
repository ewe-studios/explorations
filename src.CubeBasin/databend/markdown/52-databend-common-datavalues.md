# databend-common-datavalues

*Credits to the work of https://github.com/pola-rs/polars, which served as inspiration for the crate*.

Source `databend/src/query/datavalues/Cargo.toml:1`. This page covers `src/query/datavalues` at `7b08e8480d1c`.

## Where the code lives

`src/query/datavalues/src/lib.rs`, `src/query/datavalues/src/prelude.rs`, `src/query/datavalues/src/data_field.rs`, `src/query/datavalues/src/data_value.rs`, `src/query/datavalues/src/data_schema.rs`, `src/query/datavalues/src/variant_value.rs`.

Selected declarations and module names in source order include `data_field`, `data_schema`, `data_value`, `types`, `variant_value`, `prelude`, `DataField`, `DataValue`, `DataValueRef`, `DataSchema`, `DataSchemaRef`, `DataSchemaRefExt`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/datavalues"] --> N2["Cargo.toml"] --> N3["databend-common-datavalues"]
```

## Dependency boundary

Other manifests here that declare this name include `databend-common-expression`, `databend-storages-common-table-meta`.

Declared dependencies include `enum-as-inner`, `enum_dispatch`, `serde`, `serde_json`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-expression"] --> N1["databend-common-datavalues"] --> N2["enum-as-inner"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Manifests that reference this package

- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/datavalues`
- [databend / databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) · `dependencies` · `src/query/datavalues`

## Source coverage

This directory contains 24 tracked paths outside nested package directories. The index found declarations in 22. The following files have the most matches. Counts include fields and test helpers.

- `src/query/datavalues/src/types/data_type.rs` · 33 matches
- `src/query/datavalues/src/types/type_id.rs` · 25 matches
- `src/query/datavalues/src/types/type_interval.rs` · 20 matches
- `src/query/datavalues/src/types/mod.rs` · 16 matches

## Read the implementation

Source `databend/src/query/datavalues/src/lib.rs:20`

```rs
mod data_field;
mod data_schema;
mod data_value;
mod types;
```

Source `databend/src/query/datavalues/src/prelude.rs:18`

```rs
pub use crate::DataField;
pub use crate::DataSchema;
pub use crate::DataSchemaRef;
pub use crate::DataSchemaRefExt;
```

Source `databend/src/query/datavalues/src/data_field.rs:15`

```rs
use crate::TypeID;
use crate::remove_nullable;
use crate::types::data_type::DataType;
use crate::types::data_type::DataTypeImpl;
```

## Verification

**Change impact.** Check the contract in `databend-common-expression` when changing `databend-common-datavalues`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](53-databend-enterprise-query.md)
