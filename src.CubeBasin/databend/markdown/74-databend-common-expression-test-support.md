# databend-common-expression-test-support

Provides expression test support support within Databend. Check the consumers below to identify which services include it.

Source `databend/src/query/expression/test-support/Cargo.toml:1`. This page covers `src/query/expression/test-support` at `7b08e8480d1c`.

## Where the code lives

`src/query/expression/test-support/src/lib.rs`.

Selected declarations and module names in source order include `parse_raw_expr`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/expression/test-support"] --> N2["Cargo.toml"] --> N3["databend-common-expression-test-support"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-base`, `databend-common-expression`.

Declared dependencies include `databend-common-ast`, `databend-common-base`, `databend-common-expression`, `log`, `match-template`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-expression-test-support"] --> N1["databend-common-ast"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`

### Manifests that reference this package

- [databend / databend-common-expression](55-databend-common-expression.md) · `dev-dependencies` · `src/query/expression/test-support`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dev-dependencies` · `src/query/expression/test-support`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dev-dependencies` · `src/query/expression/test-support`
- [databend / databend-storages-common-index](90-databend-storages-common-index.md) · `dev-dependencies` · `src/query/expression/test-support`

## Source coverage

This directory contains 2 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `src/query/expression/test-support/src/lib.rs` · 7 matches

## Read the implementation

Source `databend/src/query/expression/test-support/src/lib.rs:15`

```rs
use databend_common_ast::ast::BinaryOperator;
use databend_common_ast::ast::ColumnRef;
use databend_common_ast::ast::Expr;
use databend_common_ast::ast::Expr as AExpr;
```

Source `databend/src/query/expression/test-support/src/lib.rs:19`

```rs
use databend_common_ast::ast::FunctionCall;
use databend_common_ast::ast::IntervalKind;
use databend_common_ast::ast::Literal;
use databend_common_ast::ast::Literal as ASTLiteral;
```

Source `databend/src/query/expression/test-support/src/lib.rs:23`

```rs
use databend_common_ast::ast::MapAccessor;
use databend_common_ast::ast::UnaryOperator;
use databend_common_ast::ast::Weekday;
use databend_common_ast::parser::Dialect;
```

## Verification

**Integration check.** Resolve `databend-common-ast` in the environment that builds `databend-common-expression-test-support`. Record the version before comparing results across deployments.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](75-databend-common-pipeline-transforms.md)
