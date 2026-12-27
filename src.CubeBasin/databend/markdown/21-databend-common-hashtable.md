# databend-common-hashtable

Provides hash tables for keyed operations such as grouping.

Source `databend/src/common/hashtable/Cargo.toml:1`. This page covers `src/common/hashtable` at `7b08e8480d1c`.

## Where the code lives

`src/common/hashtable/src/lib.rs`, `src/common/hashtable/src/utils.rs`, `src/common/hashtable/src/table0.rs`, `src/common/hashtable/src/traits.rs`, `src/common/hashtable/src/row_ptr.rs`, `src/common/hashtable/src/keys_ref.rs`.

Selected declarations and module names in source order include `traits`, `table0`, `Hashed`, `HashMap`, `HashMapIter`, `HashMapIterMut`, `HashSet`, `HashSetIter`, `HashSetIterMut`, `StackHashMap`, `StackHashMapIter`, `StackHashMapIterMut`, `StackHashSet`, `StackHashSetIter`, `StackHashSetIterMut`, `ShortStringHashMap`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/common/hashtable"] --> N2["Cargo.toml"] --> N3["databend-common-hashtable"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`.

Other manifests here that declare this name include `databend-common-expression`, `databend-common-functions`, `databend-query`, `databend-common-storages-fuse`, `databend-common-users`.

Declared dependencies include `databend-common-base`, `ahash`, `bumpalo`, `ethnum`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-expression"] --> N1["databend-common-hashtable"] --> N2["databend-common-base"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`

### Manifests that reference this package

- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/common/hashtable`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/common/hashtable`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/common/hashtable`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/common/hashtable`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/common/hashtable`

## Source coverage

This directory contains 16 tracked paths outside nested package directories. The index found declarations in 14. The following files have the most matches. Counts include fields and test helpers.

- `src/common/hashtable/src/short_string_hashtable.rs` · 112 matches
- `src/common/hashtable/src/traits.rs` · 86 matches
- `src/common/hashtable/src/table0.rs` · 52 matches
- `src/common/hashtable/src/hashtable.rs` · 47 matches

## Read the implementation

Source `databend/src/common/hashtable/src/lib.rs:24`

```rs
mod container;

mod hashtable;
mod keys_ref;
```

Source `databend/src/common/hashtable/src/lib.rs:28`

```rs
mod prehashed_table;
mod row_ptr;
mod short_string_hashtable;
mod stack_hashtable;
```

Source `databend/src/common/hashtable/src/lib.rs:32`

```rs
mod table0;
mod table_empty;
pub mod traits;
mod utils;
```

## Verification

Start with `src/common/hashtable/tests/it/main.rs`, `src/common/hashtable/tests/it/prehashed_table.rs`.

**Change impact.** Check the contract in `databend-common-expression` when changing `databend-common-hashtable`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](22-databend-common-http.md)
