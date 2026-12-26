# bench-durable

Optional durable-process benchmark harness

Source `openraft/benchmarks/durable/Cargo.toml:1`. This page covers `benchmarks/durable` at `a327dcadfdf6`.

## Where the code lives

`benchmarks/durable/src/main.rs`, `benchmarks/durable/src/load/main.rs`, `benchmarks/durable/src/wal.rs`, `benchmarks/durable/src/clock.rs`, `benchmarks/durable/src/rocks.rs`, `benchmarks/durable/src/faults.rs`.

Selected declarations and module names in source order include `Faults`, `enable`, `report`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["benchmarks/durable"] --> N2["Cargo.toml"] --> N3["bench-durable"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `app-http`, `log-wal`, `raft-kv-log-wal-sm-mem`, `raft-kv-rocksdb`, `openraft`, `types-kv`.

Declared dependencies include `app-http`, `log-wal`, `raft-kv-log-wal-sm-mem`, `raft-kv-rocksdb`, `openraft`, `types-kv`, `bytes`, `futures`, `clap`, `http-body-util`, `hyper`, `hyper-util`, `libc`, `raft-log`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["bench-durable"] --> N1["app-http"]
```

## Read the implementation

Source `openraft/benchmarks/durable/src/main.rs:5`

```rs
use std::path::PathBuf;
use std::sync::Arc;

use clap::Parser;
```

Source `openraft/benchmarks/durable/src/load/main.rs:12`

```rs
mod acknowledged;
#[path = "../clock.rs"]
mod clock;
mod cpu;
```

Source `openraft/benchmarks/durable/src/main.rs:11`

```rs
mod append_reply;
mod append_session;
mod append_stream;
mod benchmark_metrics;
```

## Verification

Start with `benchmarks/durable/src/append_session/append_session_test.rs`, `benchmarks/durable/src/load/main_test.rs`.

**Integration check.** Resolve `app-http` in the environment that builds `bench-durable`. Record the version before comparing results across deployments.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](18-bench-grpc-groups.md)
