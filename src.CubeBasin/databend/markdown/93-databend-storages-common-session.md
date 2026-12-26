# databend-storages-common-session

Provides shared storage support for session. Compare the importing engines below before attributing that behavior to Iceberg.

Source `databend/src/query/storages/common/session/Cargo.toml:1`. This page covers `src/query/storages/common/session` at `7b08e8480d1c`.

## Where the code lives

`src/query/storages/common/session/src/lib.rs`, `src/query/storages/common/session/src/temp_table.rs`, `src/query/storages/common/session/src/transaction.rs`, `src/query/storages/common/session/src/session_state.rs`.

Selected declarations and module names in source order include `temp_table`, `transaction`, `session_state`, `TempTblMgr`, `TempTable`, `ResolvedTempTables`, `abort_staged_temp_table`, `drop_table_by_id`, `drop_all_temp_tables`, `TempTblMgrRef`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/query/storages/common/session"] --> N2["Cargo.toml"] --> N3["databend-storages-common-session"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-exception`, `databend-common-meta-app`, `databend-common-storage`, `databend-storages-common-blocks`, `databend-storages-common-table-meta`.

Other manifests here that declare this name include `databend-common-catalog`, `databend-query`, `databend-common-sql-test-support`, `databend-common-storages-fuse`.

Declared dependencies include `databend-common-exception`, `databend-common-meta-app`, `databend-common-storage`, `databend-meta-client`, `databend-storages-common-blocks`, `databend-storages-common-table-meta`, `chrono`, `log`, `opendal`, `parking_lot`, `serde`, `uuid`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-catalog"] --> N1["databend-storages-common-session"] --> N2["databend-common-exception"]
```

## Read the implementation

Source `databend/src/query/storages/common/session/src/lib.rs:15`

```rs
mod temp_table;
mod transaction;
pub use temp_table::ResolvedTempTables;
pub use temp_table::TempTblMgr;
```

Source `databend/src/query/storages/common/session/src/temp_table.rs:15`

```rs
use std::collections::BTreeMap;
use std::collections::HashMap;
use std::collections::HashSet;
use std::collections::hash_map::Entry;
```

Source `databend/src/query/storages/common/session/src/lib.rs:19`

```rs
pub use temp_table::TempTblMgrRef;
pub use transaction::TxnManager;
pub use transaction::TxnManagerRef;
pub use transaction::TxnState;
```

## Verification

**Change impact.** Check the contract in `databend-common-catalog` when changing `databend-storages-common-session`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](94-databend-storages-common-stage.md)
