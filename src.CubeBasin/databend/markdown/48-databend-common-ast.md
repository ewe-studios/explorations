# databend-common-ast

SQL parser for Databend

Source `databend/src/query/ast/Cargo.toml:1`. This page covers `src/query/ast` at `7b08e8480d1c`.

## Where the code lives

`src/query/ast/src/lib.rs`, `src/query/ast/src/ast/statements/index.rs`, `src/query/ast/src/ast/statements/worker.rs`, `src/query/ast/src/span.rs`, `src/query/ast/src/visit.rs`, `src/query/ast/src/visitor.rs`.

Selected declarations and module names in source order include `ast`, `parser`, `span`, `visit`, `parser_error`, `visitor`, `Result`, `TableIndexType`, `CreateTableIndexStmt`, `DropTableIndexStmt`, `RefreshTableIndexStmt`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/ast"] --> N2["Cargo.toml"] --> N3["databend-common-ast"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast-visit-derive`.

Other manifests here that declare this name include `databend-common-exception`, `databend-common-storage`, `databend-common-meta-app`, `databend-common-catalog`, `databend-enterprise-query`, `databend-common-expression`, `databend-common-expression-test-support`, `databend-common-functions`, `databend-common-management`, `databend-common-script`, `databend-query`, `databend-common-settings`, `databend-common-sql`, `databend-common-sql-test-support`, `databend-storages-common-index`, `databend-storages-common-stage`, `databend-common-storages-fuse`, `databend-common-storages-iceberg`, `databend-common-storages-information-schema`, `databend-common-storages-paimon`, `databend-common-storages-parquet`, `databend-common-storages-stage`, `databend-common-storages-system`, `databend-query-task-support`, `databend-common-users`, `databend-planner-replay`.

Declared dependencies include `databend-common-ast-visit-derive`, `derive-visitor`, `educe`, `enum-as-inner`, `ethnum`, `fast-float2`, `fastrace`, `hex`, `indent`, `itertools`, `logos`, `memchr`, `nom`, `nom-rule`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-exception"] --> N1["databend-common-ast"] --> N2["databend-common-ast-visit-derive"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast-visit-derive](72-databend-common-ast-visit-derive.md) · `dependencies` · `src/query/ast/visit_derive`

### Manifests that reference this package

- [databend / databend-common-catalog](49-databend-common-catalog.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-expression-test-support](74-databend-common-expression-test-support.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-management](58-databend-common-management.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-script](60-databend-common-script.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-settings](63-databend-common-settings.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-sql-test-support](76-databend-common-sql-test-support.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-storage](27-databend-common-storage.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-storages-fuse](79-databend-common-storages-fuse.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-storages-iceberg](80-databend-common-storages-iceberg.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-storages-information-schema](81-databend-common-storages-information-schema.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-storages-paimon](83-databend-common-storages-paimon.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-storages-parquet](84-databend-common-storages-parquet.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-storages-stage](85-databend-common-storages-stage.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-storages-system](87-databend-common-storages-system.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-users](67-databend-common-users.md) · `dependencies` · `src/query/ast`
- [databend / databend-enterprise-query](53-databend-enterprise-query.md) · `dependencies` · `src/query/ast`
- [databend / databend-planner-replay](68-databend-planner-replay.md) · `dependencies` · `src/query/ast`
- [databend / databend-query-task-support](66-databend-query-task-support.md) · `dependencies` · `src/query/ast`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/ast`
- [databend / databend-storages-common-index](90-databend-storages-common-index.md) · `dependencies` · `src/query/ast`
- [databend / databend-storages-common-stage](94-databend-storages-common-stage.md) · `dependencies` · `src/query/ast`

## Source coverage

This directory contains 128 tracked paths outside nested package directories. The index found declarations in 111. The following files have the most matches. Counts include fields and test helpers.

- `src/query/ast/src/parser/token.rs` · 746 matches
- `src/query/ast/src/ast/statements/statement.rs` · 258 matches
- `src/query/ast/src/ast/expr.rs` · 255 matches
- `src/query/ast/src/ast/statements/table.rs` · 245 matches

## Read the implementation

Source `databend/src/query/ast/src/lib.rs:18`

```rs
pub mod ast;
pub mod parser;
mod parser_error;
pub mod span;
```

Source `databend/src/query/ast/src/ast/statements/index.rs:15`

```rs
use std::collections::BTreeMap;
use std::fmt::Display;
use std::fmt::Formatter;
```

Source `databend/src/query/ast/src/lib.rs:22`

```rs
pub mod visit;
mod visitor;

pub use parser_error::ParseError;
```

## Verification

Start with `src/query/ast/tests/it/decimal.rs`, `src/query/ast/tests/it/display.rs`, `src/query/ast/tests/it/identifier.rs`, `src/query/ast/tests/it/main.rs`.

**Change impact.** Check the contract in `databend-common-exception` when changing `databend-common-ast`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](49-databend-common-catalog.md)
