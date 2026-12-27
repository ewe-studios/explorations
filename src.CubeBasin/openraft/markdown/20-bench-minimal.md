# bench-minimal

Minimal openraft benchmark with in-memory store and no network

Source `openraft/benchmarks/minimal/Cargo.toml:1`. This page covers `benchmarks/minimal` at `a327dcadfdf6`.

## Where the code lives

`benchmarks/minimal/src/lib.rs`, `benchmarks/minimal/src/store.rs`, `benchmarks/minimal/src/delays.rs`, `benchmarks/minimal/src/network.rs`, `benchmarks/minimal/src/profile.rs`, `benchmarks/minimal/src/byte_rate.rs`.

Selected declarations and module names in source order include `network`, `store`, `profile`, `profile_request`, `profile_value`, `apply_pipeline`, `ClientRequest`, `ClientResponse`, `NodeId`, `SnapshotData`, `TypeConfig`, `StoredSnapshot`, `StateMachine`, `LogStore`, `StateMachineStore`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["benchmarks/minimal"] --> N2["Cargo.toml"] --> N3["bench-minimal"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`.

Declared dependencies include `openraft`, `anyhow`, `clap`, `futures`, `libc`, `serde`, `serde_json`, `tokio`, `tracing`, `console-subscriber`, `tracing-flame`, `tracing-subscriber`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["bench-minimal"] --> N1["openraft"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`
- [openraft / openraft](08-openraft.md) · `dev-dependencies` · `../../openraft`

## Source coverage

This directory contains 64 tracked paths outside nested package directories. The index found declarations in 60. The following files have the most matches. Counts include fields and test helpers.

- `benchmarks/minimal/scripts/process_profile.py` · 147 matches
- `benchmarks/minimal/src/bin/bench/apply_pipeline.rs` · 122 matches
- `benchmarks/minimal/src/store.rs` · 121 matches
- `benchmarks/minimal/src/bin/bench.rs` · 116 matches

## Read the implementation

Source `openraft/benchmarks/minimal/src/lib.rs:6`

```rs
use clap as _;
#[cfg(feature = "console-subscriber")]
use console_subscriber as _;
use libc as _;
```

Source `openraft/benchmarks/minimal/src/store.rs:3`

```rs
use std::collections::BTreeMap;
use std::collections::HashMap;
use std::collections::VecDeque;
use std::fmt;
```

Source `openraft/benchmarks/minimal/src/lib.rs:11`

```rs
use tracing_flame as _;
#[cfg(feature = "tracing-subscriber")]
use tracing_subscriber as _;
```

## Verification

Start with `benchmarks/minimal/scripts/benchmark_tools_test.py`, `benchmarks/minimal/scripts/cpu_profile_audit_test.py`, `benchmarks/minimal/scripts/process_profile_test.py`, `benchmarks/minimal/scripts/write_trace_test.py`.

**Integration check.** Resolve `openraft` in the environment that builds `bench-minimal`. Record the version before comparing results across deployments.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](21-app-http.md)
