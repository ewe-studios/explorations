# databend-meta-store-compat

Pre-V004 sled layout: upgrade to V004 and export

Source `databend-meta/crates/server/store-compat/Cargo.toml:1`. This page covers `crates/server/store-compat` at `84ad247d07af`.

## Where the code lives

`crates/server/store-compat/src/lib.rs`, `crates/server/store-compat/src/db_exporter.rs`, `crates/server/store-compat/src/golden_test.rs`, `crates/server/store-compat/src/ondisk/mod.rs`, `crates/server/store-compat/src/sled_compat/mod.rs`, `crates/server/store-compat/src/ondisk/ondisk_test.rs`.

Selected declarations and module names in source order include `db_exporter`, `ondisk`, `sled_compat`, `DBExporter`, `OnDisk`, `adapter`, `key_spaces`, `log_importer`, `log_meta`, `raft_state_kv`, `sled_header`, `state_machine_meta`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/server/store-compat"] --> N2["Cargo.toml"] --> N3["databend-meta-store-compat"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta-leveled-store`, `databend-meta-raft-config`, `databend-meta-raft-log`, `databend-meta-runtime-api`, `databend-meta-sled-store`, `databend-meta-snapshot-db`, `databend-meta-snapshot-store`, `databend-meta-storage-types`, `databend-meta-types`.

Other manifests here that declare this name include `databend-meta`.

Declared dependencies include `anyerror`, `anyhow`, `databend-meta-leveled-store`, `databend-meta-raft-config`, `databend-meta-raft-log`, `databend-meta-runtime-api`, `databend-meta-sled-store`, `databend-meta-snapshot-db`, `databend-meta-snapshot-store`, `databend-meta-storage-types`, `databend-meta-types`, `derive_more`, `fastrace`, `fs_extra`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta"] --> N1["databend-meta-store-compat"] --> N2["anyerror"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend-meta / databend-meta-leveled-store](16-databend-meta-leveled-store.md) · `dependencies` · `crates/server/leveled-store`
- [databend-meta / databend-meta-leveled-store](16-databend-meta-leveled-store.md) · `dev-dependencies` · `crates/server/leveled-store`
- [databend-meta / databend-meta-raft-config](18-databend-meta-raft-config.md) · `dependencies` · `crates/server/raft-config`
- [databend-meta / databend-meta-raft-log](19-databend-meta-raft-log.md) · `dependencies` · `crates/server/raft-log`
- [databend-meta / databend-meta-runtime-api](11-databend-meta-runtime-api.md) · `dependencies` · `crates/common/runtime-api`
- [databend-meta / databend-meta-sled-store](22-databend-meta-sled-store.md) · `dependencies` · `crates/server/sled-store`
- [databend-meta / databend-meta-snapshot-db](23-databend-meta-snapshot-db.md) · `dependencies` · `crates/server/snapshot-db`
- [databend-meta / databend-meta-snapshot-store](24-databend-meta-snapshot-store.md) · `dependencies` · `crates/server/snapshot-store`
- [databend-meta / databend-meta-storage-types](26-databend-meta-storage-types.md) · `dependencies` · `crates/server/storage-types`
- [databend-meta / databend-meta-types](28-databend-meta-types.md) · `dependencies` · `crates/server/types`
- [databend-meta / databend-meta-types](28-databend-meta-types.md) · `dev-dependencies` · `crates/server/types`

### Manifests that reference this package

- [databend-meta / databend-meta](21-databend-meta.md) · `dependencies` · `crates/server/store-compat`

## Source coverage

This directory contains 20 tracked paths outside nested package directories. The index found declarations in 16. The following files have the most matches. Counts include fields and test helpers.

- `crates/server/store-compat/src/sled_compat/key_spaces.rs` · 82 matches
- `crates/server/store-compat/src/ondisk/ondisk_test.rs` · 23 matches
- `crates/server/store-compat/src/ondisk/mod.rs` · 18 matches
- `crates/server/store-compat/src/sled_compat/state_machine_meta.rs` · 13 matches

## Read the implementation

Source `databend-meta/crates/server/store-compat/src/lib.rs:26`

```rs
pub mod db_exporter;
pub mod ondisk;
pub mod sled_compat;
```

Source `databend-meta/crates/server/store-compat/src/db_exporter.rs:17`

```rs
use std::future;
use std::io;

use databend_meta_snapshot_db::DB;
```

Source `databend-meta/crates/server/store-compat/src/golden_test.rs:19`

```rs
use std::collections::BTreeSet;
use std::path::PathBuf;

use databend_meta_raft_config::data_version::DataVersion;
```

## Verification

Start with `crates/server/store-compat/src/golden_test.rs`, `crates/server/store-compat/src/ondisk/ondisk_test.rs`, `crates/server/store-compat/tests/it/main.rs`, `crates/server/store-compat/tests/it/types.rs`.

**Change impact.** Check the contract in `databend-meta` when changing `databend-meta-store-compat`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](28-databend-meta-types.md)
