# databend-meta-compat-old

Exercises metadata compatibility for old. Check this fixture when changing persisted data across releases.

Source `databend-meta/crates/tests/raft-protocol-compat/bin-v260205.4.0/Cargo.toml:1`. This page covers `crates/tests/raft-protocol-compat/bin-v260205.4.0` at `84ad247d07af`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/tests/raft-protocol-compat/bin-v260205.4.0"] --> N2["Cargo.toml"] --> N3["databend-meta-compat-old"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta`, `databend-meta-client`, `databend-meta-runtime-api`, `databend-meta-types`.

Declared dependencies include `anyhow`, `clap`, `databend-meta`, `databend-meta-client`, `databend-meta-runtime-api`, `databend-meta-types`, `env_logger`, `log`, `openraft`, `openraft-rt`, `openraft-rt-tokio`, `rotbl`, `serde`, `serde_json`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-compat-old"] --> N1["anyhow"]
```

## Source coverage

This directory contains 3 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `crates/tests/raft-protocol-compat/bin-v260205.4.0/src/main.rs` · 67 matches

## Read the implementation

Source `databend-meta/crates/tests/raft-protocol-compat/bin-v260205.4.0/Cargo.toml:1`

```toml
[package]
name = "databend-meta-compat-old"
version = "0.1.0"
edition = "2024"
```

Source `databend-meta/crates/tests/raft-protocol-compat/bin-v260205.4.0/Cargo.toml:17`

```toml
databend-meta-client = { git = "https://github.com/databendlabs/databend-meta.git", tag = "v260205.4.0" }
databend-meta-runtime-api = { git = "https://github.com/databendlabs/databend-meta.git", tag = "v260205.4.0" }
databend-meta-types = { git = "https://github.com/databendlabs/databend-meta.git", tag = "v260205.4.0" }
env_logger = "0.11"
```

Source `databend-meta/crates/tests/raft-protocol-compat/bin-v260205.4.0/Cargo.toml:33`

```toml
serde_json = "1"
tokio = { version = "1.35", features = ["full"] }
tokio-stream = { version = "0.1.11", features = ["net"] }
tonic = "0.13"
```

## Verification

Start with `crates/tests/raft-protocol-compat/bin-v260205.4.0/Cargo.lock`, `crates/tests/raft-protocol-compat/bin-v260205.4.0/Cargo.toml`, `crates/tests/raft-protocol-compat/bin-v260205.4.0/src/main.rs`.

**Integration check.** Resolve `anyhow` in the environment that builds `databend-meta-compat-old`. Record the version before comparing results across deployments.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](32-databend-meta-compat-v260629-12-0.md)
