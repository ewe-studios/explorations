# databend-benchmark

Runs database benchmarks. Hold the dataset and query mix fixed when comparing revisions.

Source `databend/benchmark/Cargo.toml:1`. This page covers `benchmark` at `7b08e8480d1c`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["benchmark"] --> N2["Cargo.toml"] --> N3["databend-benchmark"]
```

## Dependency boundary

Declared dependencies include `anyhow`, `chrono`, `databend-driver`, `serde`, `serde_json`, `tokio`, `tokio-stream`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-benchmark"] --> N1["anyhow"]
```

## Source coverage

This directory contains 118 tracked paths outside nested package directories. The index found declarations in 14. The following files have the most matches. Counts include fields and test helpers.

- `benchmark/src/bin/benchmark_cloud.rs` · 100 matches
- `benchmark/benchmark_cloud_load.py` · 53 matches
- `benchmark/test_benchmark_cloud_load.py` · 14 matches
- `benchmark/tpch/create_local.sql` · 8 matches

## Read the implementation

Source `databend/benchmark/Cargo.toml:1`

```toml
[package]
name = "databend-benchmark"
version = "0.1.0"
edition = "2021"
```

Source `databend/benchmark/Cargo.toml:7`

```toml
[[bin]]
name = "benchmark-cloud"
path = "src/bin/benchmark_cloud.rs"
```

Source `databend/benchmark/Cargo.toml:14`

```toml
databend-driver = "0.34.0"
serde = { version = "1", features = ["derive"] }
serde_json = "1"
tokio = { version = "1", features = ["macros", "rt-multi-thread", "time"] }
```

## Verification

**Integration check.** Resolve `anyhow` in the environment that builds `databend-benchmark`. Record the version before comparing results across deployments.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](04-benchmark.md)
