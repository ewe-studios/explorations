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
