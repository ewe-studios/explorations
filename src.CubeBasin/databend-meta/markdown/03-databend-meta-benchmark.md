# databend-meta-benchmark

3-node Raft cluster contention benchmark.

Source `databend-meta/benchmark/Cargo.toml:1`. This page covers `benchmark` at `84ad247d07af`.

## Where the code lives

`benchmark/src/bin/meta_worker_contention.rs`, `benchmark/src/bin/cluster_3node_contention.rs`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["benchmark"] --> N2["Cargo.toml"] --> N3["databend-meta-benchmark"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta-client`, `databend-meta-runtime-api`, `databend-meta-test-harness`.

Declared dependencies include `anyhow`, `databend-meta-client`, `databend-meta-runtime-api`, `databend-meta-test-harness`, `env_logger`, `rand`, `tokio`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-benchmark"] --> N1["anyhow"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend-meta / databend-meta-client](05-databend-meta-client.md) · `dependencies` · `crates/client/client`
- [databend-meta / databend-meta-runtime-api](11-databend-meta-runtime-api.md) · `dependencies` · `crates/common/runtime-api`
- [databend-meta / databend-meta-test-harness](12-databend-meta-test-harness.md) · `dependencies` · `crates/common/test-harness`

## Source coverage

This directory contains 3 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `benchmark/src/bin/cluster_3node_contention.rs` · 15 matches
- `benchmark/src/bin/meta_worker_contention.rs` · 14 matches

## Read the implementation

Source `databend-meta/benchmark/src/bin/meta_worker_contention.rs:1`

```rs
use std::sync::Arc;
use std::sync::atomic::AtomicBool;
use std::sync::atomic::AtomicU64;
use std::sync::atomic::Ordering;
```

Source `databend-meta/benchmark/src/bin/meta_worker_contention.rs:5`

```rs
use std::time::Duration;
use std::time::Instant;

use databend_meta_client::ClientHandle;
```

Source `databend-meta/benchmark/src/bin/meta_worker_contention.rs:9`

```rs
use databend_meta_client::DEFAULT_GRPC_MESSAGE_SIZE;
use databend_meta_client::MetaGrpcClient;
use databend_meta_client::kvapi::KvApiExt;
use databend_meta_client::types::MatchSeq;
```

## Verification

**Integration check.** Resolve `anyhow` in the environment that builds `databend-meta-benchmark`. Record the version before comparing results across deployments.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](04-databend-meta-client-base.md)
