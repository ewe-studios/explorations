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
