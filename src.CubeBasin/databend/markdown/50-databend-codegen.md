# databend-codegen

Generates source used by the engine build.

Source `databend/src/query/codegen/Cargo.toml:1`. This page covers `src/query/codegen` at `7b08e8480d1c`.

## Where the code lives

`src/query/codegen/src/lib.rs`, `src/query/codegen/src/writes/mod.rs`, `src/query/codegen/src/bin/codegen.rs`, `src/query/codegen/src/writes/hilbert_lut.rs`, `src/query/codegen/src/writes/arithmetics_type.rs`.

Selected declarations and module names in source order include `writes`, `arithmetics_type`, `hilbert_lut`, `codegen_hilbert_lut`, `OP`, `codegen_arithmetic_type`, `ResultTypeOfBinary`, `ResultTypeOfUnary`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/codegen"] --> N2["Cargo.toml"] --> N3["databend-codegen"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-expression`.

Declared dependencies include `databend-common-expression`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-codegen"] --> N1["databend-common-expression"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`

## Source coverage

This directory contains 6 tracked paths outside nested package directories. The index found declarations in 5. The following files have the most matches. Counts include fields and test helpers.

- `src/query/codegen/src/writes/arithmetics_type.rs` · 14 matches
- `src/query/codegen/src/writes/mod.rs` · 2 matches
- `src/query/codegen/src/writes/hilbert_lut.rs` · 2 matches
- `src/query/codegen/src/lib.rs` · 1 matches

## Read the implementation

Source `databend/src/query/codegen/src/writes/mod.rs:15`

```rs
mod arithmetics_type;
mod hilbert_lut;

pub use arithmetics_type::*;
```

Source `databend/src/query/codegen/src/bin/codegen.rs:15`

```rs
fn main() {
    databend_codegen::writes::codegen_arithmetic_type();
    databend_codegen::writes::codegen_hilbert_lut();
}
```

Source `databend/src/query/codegen/src/writes/hilbert_lut.rs:15`

```rs
use std::fs::File;
use std::io::Write;
use std::path::Path;
```

## Verification

**Integration check.** Resolve `databend-common-expression` in the environment that builds `databend-codegen`. Record the version before comparing results across deployments.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](51-databend-common-config.md)
