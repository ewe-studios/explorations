# databend-meta source map

Databend Meta maintains replicated state for the database. Its state machine applies log entries and exposes reads over a leveled map.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/databend-meta`

Remote `git@github.com:databendlabs/databend-meta.git`

Revision `84ad247d07afd0b5492888535e4593e144d0d7a5` · use revision for version · Rust, Python

Repository owner `databendlabs` · License record `LICENSE`

## Package boundaries

- [databend-meta](02-databend-meta.md) — `Cargo.toml`
- [databend-meta-benchmark](03-databend-meta-benchmark.md) — `benchmark/Cargo.toml`
- [databend-meta-client-base](04-databend-meta-client-base.md) — `crates/client/base/Cargo.toml`
- [databend-meta-client](05-databend-meta-client.md) — `crates/client/client/Cargo.toml`
- [databend-meta-kvapi-test-suite](06-databend-meta-kvapi-test-suite.md) — `crates/client/kvapi-test-suite/Cargo.toml`
- [databend-meta-kvapi-tests](07-databend-meta-kvapi-tests.md) — `crates/client/kvapi-tests/Cargo.toml`
- [databend-meta-kvapi](08-databend-meta-kvapi.md) — `crates/client/kvapi/Cargo.toml`
- [databend-meta-client-types](09-databend-meta-client-types.md) — `crates/client/types/Cargo.toml`
- [databend-meta-proto](10-databend-meta-proto.md) — `crates/common/proto/Cargo.toml`
- [databend-meta-runtime-api](11-databend-meta-runtime-api.md) — `crates/common/runtime-api/Cargo.toml`
- [databend-meta-test-harness](12-databend-meta-test-harness.md) — `crates/common/test-harness/Cargo.toml`
- [databend-meta-version](13-databend-meta-version.md) — `crates/common/version/Cargo.toml`
- [databend-meta-base](14-databend-meta-base.md) — `crates/server/base/Cargo.toml`
- [databend-meta-grpc-types](15-databend-meta-grpc-types.md) — `crates/server/grpc-types/Cargo.toml`
- [databend-meta-leveled-store](16-databend-meta-leveled-store.md) — `crates/server/leveled-store/Cargo.toml`
- [databend-meta-metrics](17-databend-meta-metrics.md) — `crates/server/metrics/Cargo.toml`
- [databend-meta-raft-config](18-databend-meta-raft-config.md) — `crates/server/raft-config/Cargo.toml`
- [databend-meta-raft-log](19-databend-meta-raft-log.md) — `crates/server/raft-log/Cargo.toml`
- [databend-meta-raft-types](20-databend-meta-raft-types.md) — `crates/server/raft-types/Cargo.toml`
- [databend-meta](21-databend-meta.md) — `crates/server/service/Cargo.toml`
- [databend-meta-sled-store](22-databend-meta-sled-store.md) — `crates/server/sled-store/Cargo.toml`
- [databend-meta-snapshot-db](23-databend-meta-snapshot-db.md) — `crates/server/snapshot-db/Cargo.toml`
- [databend-meta-snapshot-store](24-databend-meta-snapshot-store.md) — `crates/server/snapshot-store/Cargo.toml`
- [databend-meta-state-machine](25-databend-meta-state-machine.md) — `crates/server/state-machine/Cargo.toml`
- [databend-meta-storage-types](26-databend-meta-storage-types.md) — `crates/server/storage-types/Cargo.toml`
- [databend-meta-store-compat](27-databend-meta-store-compat.md) — `crates/server/store-compat/Cargo.toml`
- [databend-meta-types](28-databend-meta-types.md) — `crates/server/types/Cargo.toml`
- [databend-meta-compat-new](29-databend-meta-compat-new.md) — `crates/tests/raft-protocol-compat/bin-current/Cargo.toml`
- [databend-meta-compat-v1-2-873](30-databend-meta-compat-v1-2-873.md) — `crates/tests/raft-protocol-compat/bin-v1.2.873/Cargo.toml`
- [databend-meta-compat-old](31-databend-meta-compat-old.md) — `crates/tests/raft-protocol-compat/bin-v260205.4.0/Cargo.toml`
- [databend-meta-compat-v260629-12-0](32-databend-meta-compat-v260629-12-0.md) — `crates/tests/raft-protocol-compat/bin-v260629.12.0/Cargo.toml`
- [databend-meta-compat-v260629-7-0](33-databend-meta-compat-v260629-7-0.md) — `crates/tests/raft-protocol-compat/bin-v260629.7.0/Cargo.toml`

The inventory uses tracked files at the recorded revision. It counts 604 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["databend-meta"] --> N1["Cargo.toml"] --> N2["databend-meta"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `crates/` | 546 |
| `tests/` | 22 |
| `docs/` | 14 |
| `.github/` | 6 |
| `benchmark/` | 3 |
| `.cargo/` | 1 |

## Verification targets

Test paths include `crates/client/base/src/meta_spec.rs`, `crates/client/client/tests/it/cargo_metadata.rs`, `crates/client/client/tests/it/grpc_client.rs`, `crates/client/client/tests/it/grpc_server.rs`, `crates/client/client/tests/it/main.rs`, `crates/client/kvapi-tests/tests/it/main.rs`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["crates/server/state-machine/src/lib.rs:16"]
    N0 --> N2["crates/server/state-machine/src/state_machine.rs:35"]
    N0 --> N3["crates/server/state-machine/src/impl_raft_state_machine.rs:30"]
```

## Entry points

Source `databend-meta/crates/server/state-machine/src/lib.rs:16`

```rs
//!
//! Applies raft log entries to a [`LeveledMap`](databend_meta_leveled_store),
//! serves reads from it, and compacts it in the background. It exchanges
```

Source `databend-meta/crates/server/state-machine/src/state_machine.rs:35`

```rs
use crate::applier::Applier;
use crate::applier::applier_data::ApplierData;
use crate::applier::applier_data::OnChange;
```

Source `databend-meta/crates/server/state-machine/src/impl_raft_state_machine.rs:30`

```rs
use log::info;
use openraft::OptionalSend;
use openraft::RaftSnapshotBuilder;
```

## Continue

[First package](02-databend-meta.md) · [All repositories](../../README.md) · [openraft](../../openraft/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
