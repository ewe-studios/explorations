# databend-common-script

Provides script support within Databend. Check the consumers below to identify which services include it.

Source `databend/src/query/script/Cargo.toml:1`. This page covers `src/query/script` at `7b08e8480d1c`.

## Where the code lives

`src/query/script/src/lib.rs`, `src/query/script/src/ir.rs`, `src/query/script/src/compiler.rs`, `src/query/script/src/executor.rs`.

Selected declarations and module names in source order include `ir`, `compiler`, `executor`, `VarRef`, `SetRef`, `IterRef`, `LabelRef`, `Ref`, `ScriptIR`, `ColumnAccess`, `StatementTemplate`, `ScriptVarRef`, `ScriptVarSource`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/script"] --> N2["Cargo.toml"] --> N3["databend-common-script"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-exception`.

Other manifests here that declare this name include `databend-query`, `databend-common-sql`.

Declared dependencies include `databend-common-ast`, `databend-common-exception`, `fastrace`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-query"] --> N1["databend-common-script"] --> N2["databend-common-ast"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`

### Manifests that reference this package

- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/script`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/query/script`

## Source coverage

This directory contains 8 tracked paths outside nested package directories. The index found declarations in 5. The following files have the most matches. Counts include fields and test helpers.

- `src/query/script/src/compiler.rs` · 57 matches
- `src/query/script/src/ir.rs` · 45 matches
- `src/query/script/src/executor.rs` · 41 matches
- `src/query/script/tests/it/main.rs` · 27 matches

## Read the implementation

Source `databend/src/query/script/src/lib.rs:15`

```rs
pub mod ir;

mod compiler;
pub use compiler::compile;
```

Source `databend/src/query/script/src/ir.rs:15`

```rs
use std::fmt;
use std::fmt::Display;
use std::hash::Hash;
```

Source `databend/src/query/script/src/lib.rs:19`

```rs
pub use compiler::compile_block;

mod executor;
pub use executor::Client;
```

## Verification

Start with `src/query/script/tests/it/main.rs`, `src/query/script/tests/it/testdata/script-error.txt`, `src/query/script/tests/it/testdata/script.txt`.

**Change impact.** Check the contract in `databend-query` when changing `databend-common-script`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](61-databend-query-script-udf-support.md)
