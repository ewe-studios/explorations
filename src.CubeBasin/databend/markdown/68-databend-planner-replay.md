# databend-planner-replay

Provides planner replay support within Databend. Check the consumers below to identify which services include it.

Source `databend/src/tests/planner_replay/Cargo.toml:1`. This page covers `src/tests/planner_replay` at `7b08e8480d1c`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/tests/planner_replay"] --> N2["Cargo.toml"] --> N3["databend-planner-replay"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-ast`, `databend-common-exception`, `databend-common-sql`, `databend-common-sql-test-support`.

Declared dependencies include `databend-common-ast`, `databend-common-exception`, `databend-common-sql`, `databend-common-sql-test-support`, `serde`, `serde_json`, `tokio`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-planner-replay"] --> N1["databend-common-ast"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-ast](48-databend-common-ast.md) · `dependencies` · `src/query/ast`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-sql-test-support](76-databend-common-sql-test-support.md) · `dependencies` · `src/query/sql/test-support`
- [databend / databend-common-sql](64-databend-common-sql.md) · `dependencies` · `src/query/sql`

## Source coverage

This directory contains 2 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `src/tests/planner_replay/src/main.rs` · 19 matches

## Read the implementation

Source `databend/src/tests/planner_replay/Cargo.toml:1`

```toml
[package]
name = "databend-planner-replay"
version = { workspace = true }
authors = { workspace = true }
```

Source `databend/src/tests/planner_replay/Cargo.toml:7`

```toml
edition = { workspace = true }

[dependencies]
databend-common-ast = { workspace = true }
```

Source `databend/src/tests/planner_replay/Cargo.toml:13`

```toml
databend-common-sql-test-support = { workspace = true }
serde = { workspace = true }
serde_json = { workspace = true }
tokio = { workspace = true }
```

## Verification

Start with `src/tests/planner_replay/Cargo.toml`, `src/tests/planner_replay/src/main.rs`.

**Integration check.** Resolve `databend-common-ast` in the environment that builds `databend-planner-replay`. Record the version before comparing results across deployments.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](69-scripts.md)
