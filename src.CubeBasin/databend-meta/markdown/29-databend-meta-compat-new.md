# databend-meta-compat-new

Exercises metadata compatibility for new. Check this fixture when changing persisted data across releases.

Source `databend-meta/crates/tests/raft-protocol-compat/bin-current/Cargo.toml:1`. This page covers `crates/tests/raft-protocol-compat/bin-current` at `84ad247d07af`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/tests/raft-protocol-compat/bin-current"] --> N2["Cargo.toml"] --> N3["databend-meta-compat-new"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta`, `databend-meta-client`, `databend-meta-runtime-api`, `databend-meta-types`.

Declared dependencies include `anyhow`, `clap`, `databend-meta`, `databend-meta-client`, `databend-meta-runtime-api`, `databend-meta-types`, `env_logger`, `log`, `openraft`, `serde`, `serde_json`, `tokio`, `tokio-stream`, `tonic`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-compat-new"] --> N1["anyhow"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend-meta / databend-meta-client](05-databend-meta-client.md) · `dependencies` · `../../../client/client`
- [databend-meta / databend-meta-runtime-api](11-databend-meta-runtime-api.md) · `dependencies` · `../../../common/runtime-api`
- [databend-meta / databend-meta-types](28-databend-meta-types.md) · `dependencies` · `../../../server/types`
- [databend-meta / databend-meta](21-databend-meta.md) · `dependencies` · `../../../server/service`

## Source coverage

This directory contains 3 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `crates/tests/raft-protocol-compat/bin-current/src/main.rs` · 71 matches

## Read the implementation

Source `databend-meta/crates/tests/raft-protocol-compat/bin-current/Cargo.toml:1`

```toml
[package]
name = "databend-meta-compat-new"
version = "0.1.0"
edition = "2024"
```

Source `databend-meta/crates/tests/raft-protocol-compat/bin-current/Cargo.toml:12`

```toml

[dependencies]
anyhow = "1"
clap = { version = "4", features = ["derive"] }
```

Source `databend-meta/crates/tests/raft-protocol-compat/bin-current/Cargo.toml:24`

```toml
serde_json = "1"
tokio = { version = "1.35", features = ["full"] }
tokio-stream = { version = "0.1.11", features = ["net"] }
tonic = "0.14"
```

## Verification

Start with `crates/tests/raft-protocol-compat/bin-current/Cargo.lock`, `crates/tests/raft-protocol-compat/bin-current/Cargo.toml`, `crates/tests/raft-protocol-compat/bin-current/src/main.rs`.

**Integration check.** Resolve `anyhow` in the environment that builds `databend-meta-compat-new`. Record the version before comparing results across deployments.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](30-databend-meta-compat-v1-2-873.md)
