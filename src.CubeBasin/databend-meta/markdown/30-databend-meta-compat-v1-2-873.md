# databend-meta-compat-v1-2-873

Exercises metadata compatibility for v1-2-873. Check this fixture when changing persisted data across releases.

Source `databend-meta/crates/tests/raft-protocol-compat/bin-v1.2.873/Cargo.toml:1`. This page covers `crates/tests/raft-protocol-compat/bin-v1.2.873` at `84ad247d07af`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/tests/raft-protocol-compat/bin-v1.2.873"] --> N2["Cargo.toml"] --> N3["databend-meta-compat-v1-2-873"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta`, `databend-meta-client`, `databend-meta-runtime-api`, `databend-meta-types`, `databend-meta-version`.

Declared dependencies include `anyhow`, `clap`, `databend-meta`, `databend-meta-client`, `databend-meta-runtime-api`, `databend-meta-types`, `databend-meta-version`, `env_logger`, `log`, `openraft`, `rotbl`, `serde`, `serde_json`, `tokio`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-compat-v1-2-873"] --> N1["anyhow"]
```

## Source coverage

This directory contains 3 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `crates/tests/raft-protocol-compat/bin-v1.2.873/src/main.rs` · 67 matches

## Read the implementation

Source `databend-meta/crates/tests/raft-protocol-compat/bin-v1.2.873/Cargo.toml:1`

```toml
[package]
name = "databend-meta-compat-v1-2-873"
version = "0.1.0"
edition = "2024"
```

Source `databend-meta/crates/tests/raft-protocol-compat/bin-v1.2.873/Cargo.toml:16`

```toml
databend-meta = { git = "https://github.com/databendlabs/databend-meta.git", tag = "v1.2.873" }
databend-meta-client = { git = "https://github.com/databendlabs/databend-meta.git", tag = "v1.2.873" }
databend-meta-runtime-api = { git = "https://github.com/databendlabs/databend-meta.git", tag = "v1.2.873" }
databend-meta-types = { git = "https://github.com/databendlabs/databend-meta.git", tag = "v1.2.873" }
```

Source `databend-meta/crates/tests/raft-protocol-compat/bin-v1.2.873/Cargo.toml:31`

```toml
[package.metadata.cargo-machete]
# `rotbl = "=0.2.9"` is a transitive-version anchor for databend-meta v1.2.873,
# not directly imported by `src/main.rs`. Keeping it forces cargo to resolve
# the exact rotbl this tag was built against; cargo-machete cannot tell that
```

## Verification

Start with `crates/tests/raft-protocol-compat/bin-v1.2.873/Cargo.lock`, `crates/tests/raft-protocol-compat/bin-v1.2.873/Cargo.toml`, `crates/tests/raft-protocol-compat/bin-v1.2.873/src/main.rs`.

**Integration check.** Resolve `anyhow` in the environment that builds `databend-meta-compat-v1-2-873`. Record the version before comparing results across deployments.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](31-databend-meta-compat-old.md)
