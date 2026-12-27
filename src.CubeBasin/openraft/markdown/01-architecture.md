# openraft source map

OpenRaft supplies the consensus machinery for a replicated application. The host supplies the storage and networking implementations.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/openraft`

Remote `git@github.com:databendlabs/openraft.git`

Revision `a327dcadfdf61c36a93a329e968890517bd56caa` · use revision for version · Rust, Python

Repository owner `databendlabs` · License record `LICENSE-APACHE`

## Package boundaries

- [openraft](02-openraft.md) — `Cargo.toml`
- [openraft-legacy](03-openraft-legacy.md) — `legacy/Cargo.toml`
- [openraft-macros](04-openraft-macros.md) — `macros/Cargo.toml`
- [openraft-membership](05-openraft-membership.md) — `membership/Cargo.toml`
- [openraft-metrics-otel](06-openraft-metrics-otel.md) — `metrics-otel/Cargo.toml`
- [openraft-multi](07-openraft-multi.md) — `multiraft/Cargo.toml`
- [openraft](08-openraft.md) — `openraft/Cargo.toml`
- [openraft-rt-compio](09-openraft-rt-compio.md) — `rt-compio/Cargo.toml`
- [openraft-rt-monoio](10-openraft-rt-monoio.md) — `rt-monoio/Cargo.toml`
- [openraft-rt-sim](11-openraft-rt-sim.md) — `rt-sim/Cargo.toml`
- [openraft-rt-tokio](12-openraft-rt-tokio.md) — `rt-tokio/Cargo.toml`
- [openraft-rt](13-openraft-rt.md) — `rt/Cargo.toml`
- [tests-turmoil](14-tests-turmoil.md) — `tests-turmoil/Cargo.toml`
- [tests](15-tests.md) — `tests/Cargo.toml`
- [bench-compio-idle-spin](16-bench-compio-idle-spin.md) — `benchmarks/compio-idle-spin/Cargo.toml`
- [bench-durable](17-bench-durable.md) — `benchmarks/durable/Cargo.toml`
- [bench-grpc-groups](18-bench-grpc-groups.md) — `benchmarks/grpc-groups/Cargo.toml`
- [bench-idle-groups](19-bench-idle-groups.md) — `benchmarks/idle-groups/Cargo.toml`
- [bench-minimal](20-bench-minimal.md) — `benchmarks/minimal/Cargo.toml`
- [app-http](21-app-http.md) — `examples/app-http/Cargo.toml`
- [dir-transfer](22-dir-transfer.md) — `examples/dir-transfer/Cargo.toml`
- [log-fjall](23-log-fjall.md) — `examples/log-fjall/Cargo.toml`
- [log-mem](24-log-mem.md) — `examples/log-mem/Cargo.toml`
- [log-rocks](25-log-rocks.md) — `examples/log-rocks/Cargo.toml`
- [log-wal](26-log-wal.md) — `examples/log-wal/Cargo.toml`
- [multi-raft-kv](27-multi-raft-kv.md) — `examples/multi-raft-kv/Cargo.toml`
- [network-v1-http](28-network-v1-http.md) — `examples/network-v1-http/Cargo.toml`
- [network-v2-http](29-network-v2-http.md) — `examples/network-v2-http/Cargo.toml`
- [raft-kv-log-wal-sm-mem](30-raft-kv-log-wal-sm-mem.md) — `examples/raft-kv-log-wal-sm-mem/Cargo.toml`
- [raft-kv-memstore-dedup](31-raft-kv-memstore-dedup.md) — `examples/raft-kv-memstore-dedup/Cargo.toml`
- [raft-kv-memstore-grpc](32-raft-kv-memstore-grpc.md) — `examples/raft-kv-memstore-grpc/Cargo.toml`
- [raft-kv-memstore-network-v1](33-raft-kv-memstore-network-v1.md) — `examples/raft-kv-memstore-network-v1/Cargo.toml`
- [raft-kv-memstore-opendal-snapshot-data](34-raft-kv-memstore-opendal-snapshot-data.md) — `examples/raft-kv-memstore-opendal-snapshot-data/Cargo.toml`
- [raft-kv-memstore-single-threaded](35-raft-kv-memstore-single-threaded.md) — `examples/raft-kv-memstore-single-threaded/Cargo.toml`
- [raft-kv-memstore-weighted-membership](36-raft-kv-memstore-weighted-membership.md) — `examples/raft-kv-memstore-weighted-membership/Cargo.toml`
- [raft-kv-memstore](37-raft-kv-memstore.md) — `examples/raft-kv-memstore/Cargo.toml`
- [raft-kv-rkyv](38-raft-kv-rkyv.md) — `examples/raft-kv-rkyv/Cargo.toml`
- [raft-kv-rocksdb](39-raft-kv-rocksdb.md) — `examples/raft-kv-rocksdb/Cargo.toml`
- [sm-fjall](40-sm-fjall.md) — `examples/sm-fjall/Cargo.toml`
- [sm-mem](41-sm-mem.md) — `examples/sm-mem/Cargo.toml`
- [sm-rocks](42-sm-rocks.md) — `examples/sm-rocks/Cargo.toml`
- [types-kv](43-types-kv.md) — `examples/types-kv/Cargo.toml`
- [openraft-jepsen-app](44-openraft-jepsen-app.md) — `jepsen/openraft-test-app/Cargo.toml`
- [openraft-memstore-custom-node-id](45-openraft-memstore-custom-node-id.md) — `stores/memstore-custom-node-id/Cargo.toml`
- [openraft-memstore](46-openraft-memstore.md) — `stores/memstore/Cargo.toml`
- [openraft-golden-gen](47-openraft-golden-gen.md) — `tests/golden/gen/Cargo.toml`

The inventory uses tracked files at the recorded revision. It counts 2107 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["openraft"] --> N1["Cargo.toml"] --> N2["openraft"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `openraft/` | 588 |
| `examples/` | 270 |
| `benchmarks/` | 267 |
| `tests/` | 257 |
| `assets/` | 232 |
| `macros/` | 94 |
| `jepsen/` | 68 |
| `membership/` | 65 |
| `change-log/` | 40 |
| `tests-turmoil/` | 39 |
| `rt/` | 30 |
| `legacy/` | 25 |
| `scripts/` | 22 |
| `rt-sim/` | 21 |
| `.github/` | 20 |
| `rt-compio/` | 14 |

## Verification targets

Test paths include `benchmarks/compio-idle-spin/scripts/summarize_test.py`, `benchmarks/durable/src/append_session/append_session_test.rs`, `benchmarks/durable/src/load/main_test.rs`, `benchmarks/grpc-groups/tests/scenarios.rs`, `benchmarks/idle-groups/scripts/measure_change_test.py`, `benchmarks/minimal/scripts/benchmark_tools_test.py`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["openraft/src/raft/mod.rs:497"]
    N0 --> N2["openraft/src/raft/mod.rs:536"]
    N0 --> N3["openraft/src/raft/mod.rs:772"]
```

## Entry points

Source `openraft/openraft/src/raft/mod.rs:497`

```rs
    pub async fn new<LS, N>(
        id: C::NodeId,
        config: Arc<Config>,
```

Source `openraft/openraft/src/raft/mod.rs:536`

```rs
    pub async fn build<LS, N>(
        id: C::NodeId,
        config: Arc<Config>,
```

Source `openraft/openraft/src/raft/mod.rs:772`

```rs
    pub fn runtime_config(&self) -> RuntimeConfigHandle<'_, C> {
        RuntimeConfigHandle::new(self.inner.as_ref())
    }
```

## Continue

[First package](02-openraft.md) · [All repositories](../../README.md) · [state-machine-api](../../state-machine-api/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
