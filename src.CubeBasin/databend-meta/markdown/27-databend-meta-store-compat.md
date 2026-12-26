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
