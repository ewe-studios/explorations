# bench-compio-idle-spin

Measure what CompioRuntime's idle spin window changes for hand-offs and Raft writes

Source `openraft/benchmarks/compio-idle-spin/Cargo.toml:1`. This page covers `benchmarks/compio-idle-spin` at `a327dcadfdf6`.

## Where the code lives

`benchmarks/compio-idle-spin/src/main.rs`, `benchmarks/compio-idle-spin/src/wire.rs`, `benchmarks/compio-idle-spin/src/cluster.rs`, `benchmarks/compio-idle-spin/src/handoff.rs`, `benchmarks/compio-idle-spin/src/network.rs`, `benchmarks/compio-idle-spin/src/log_store.rs`.

Selected declarations and module names in source order include `Common`, `runtime`, `Wire`, `WireThread`, `Args`, `Report`, `run`, `Rpc`, `Router`, `Connection`, `serve`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["benchmarks/compio-idle-spin"] --> N2["Cargo.toml"] --> N3["bench-compio-idle-spin"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`, `openraft-rt-compio`.

Declared dependencies include `openraft`, `openraft-rt-compio`, `clap`, `flume`, `futures`, `libc`, `serde`, `serde_json`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["bench-compio-idle-spin"] --> N1["openraft"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft-rt-compio](09-openraft-rt-compio.md) · `dependencies` · `../../rt-compio`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`

## Source coverage

This directory contains 15 tracked paths outside nested package directories. The index found declarations in 13. The following files have the most matches. Counts include fields and test helpers.

- `benchmarks/compio-idle-spin/src/cluster.rs` · 37 matches
- `benchmarks/compio-idle-spin/src/network.rs` · 24 matches
- `benchmarks/compio-idle-spin/src/wire.rs` · 20 matches
- `benchmarks/compio-idle-spin/src/main.rs` · 20 matches

## Read the implementation

Source `openraft/benchmarks/compio-idle-spin/src/main.rs:7`

```rs
mod cluster;
mod handoff;
mod log_store;
mod network;
```

Source `openraft/benchmarks/compio-idle-spin/src/wire.rs:3`

```rs
use std::cmp::Ordering;
use std::collections::BinaryHeap;
use std::hint::spin_loop;
use std::sync::Arc;
```

Source `openraft/benchmarks/compio-idle-spin/src/main.rs:11`

```rs
mod percentiles;
mod state_machine;
mod thread_usage;
mod type_config;
```

## Verification

Start with `benchmarks/compio-idle-spin/scripts/summarize_test.py`.

**Integration check.** Resolve `openraft` in the environment that builds `bench-compio-idle-spin`. Record the version before comparing results across deployments.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](17-bench-durable.md)
