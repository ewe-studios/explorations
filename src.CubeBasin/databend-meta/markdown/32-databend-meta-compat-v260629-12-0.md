# databend-meta-compat-v260629-12-0

Exercises metadata compatibility for v260629-12-0. Check this fixture when changing persisted data across releases.

Source `databend-meta/crates/tests/raft-protocol-compat/bin-v260629.12.0/Cargo.toml:1`. This page covers `crates/tests/raft-protocol-compat/bin-v260629.12.0` at `84ad247d07af`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/tests/raft-protocol-compat/bin-v260629.12.0"] --> N2["Cargo.toml"] --> N3["databend-meta-compat-v260629-12-0"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta`, `databend-meta-client`, `databend-meta-runtime-api`, `databend-meta-types`.

Declared dependencies include `anyhow`, `clap`, `databend-meta`, `databend-meta-client`, `databend-meta-runtime-api`, `databend-meta-types`, `env_logger`, `log`, `openraft`, `serde`, `serde_json`, `tokio`, `tokio-stream`, `tonic`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-compat-v260629-12-0"] --> N1["anyhow"]
```

## Source coverage

This directory contains 3 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `crates/tests/raft-protocol-compat/bin-v260629.12.0/src/main.rs` · 68 matches

## Read the implementation

Source `databend-meta/crates/tests/raft-protocol-compat/bin-v260629.12.0/Cargo.toml:1`

```toml
[package]
name = "databend-meta-compat-v260629-12-0"
version = "0.1.0"
edition = "2024"
```

Source `databend-meta/crates/tests/raft-protocol-compat/bin-v260629.12.0/Cargo.toml:12`

```toml

[dependencies]
anyhow = "1"
clap = { version = "4", features = ["derive"] }
```

Source `databend-meta/crates/tests/raft-protocol-compat/bin-v260629.12.0/Cargo.toml:24`

```toml
serde_json = "1"
tokio = { version = "1.35", features = ["full"] }
tokio-stream = { version = "0.1.11", features = ["net"] }
tonic = "0.14"
```

## Verification

Start with `crates/tests/raft-protocol-compat/bin-v260629.12.0/Cargo.lock`, `crates/tests/raft-protocol-compat/bin-v260629.12.0/Cargo.toml`, `crates/tests/raft-protocol-compat/bin-v260629.12.0/src/main.rs`.

**Integration check.** Resolve `anyhow` in the environment that builds `databend-meta-compat-v260629-12-0`. Record the version before comparing results across deployments.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](33-databend-meta-compat-v260629-7-0.md)
