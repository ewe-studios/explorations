---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/databend-meta
repository: git@github.com:databendlabs/databend-meta.git
explored_at: 2026-12-26T16:02:59+00:00
language: Rust, Python
---
# databend-meta — Replicate database metadata

Databend Meta maintains replicated state for the database. Its state machine applies log entries and exposes reads over a leveled map.

[All repositories](../README.md) · [openraft](../openraft/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The state machine, compactor and snapshot store split update, consolidation and persistence responsibilities. The Raft implementation connects log application to this state. A database metadata snapshot and a snapshot of event table files answer different recovery questions.

```mermaid
flowchart TD
    N0["Replicated log"] --> N1["State machine"] --> N2["Leveled map"]
```

## What to check in a product

**Key insight.** After recovery verify that the database resolves a table. Then verify the selected table snapshot and the rows it contains. Success at the first step does not establish the second. A managed Basin deployment does not require a separate Meta service.

```mermaid
flowchart TD
    N0["State machine"] --> N1["Snapshot store"] --> N2["Recovery"]
```

## Source evidence

Source `databend-meta/crates/server/state-machine/src/lib.rs:16`

```rs
//!
//! Applies raft log entries to a [`LeveledMap`](databend_meta_leveled_store),
//! serves reads from it, and compacts it in the background. It exchanges
//! snapshot `DB`s with the snapshot store but does not know how those files are
//! written or shipped.
```

Source `databend-meta/crates/server/state-machine/src/state_machine.rs:35`

```rs
use crate::applier::Applier;
use crate::applier::applier_data::ApplierData;
use crate::applier::applier_data::OnChange;

/// Called when a snapshot replaced the state machine, see
/// [`RaftStateMachineStore::do_install_snapshot`](crate::RaftStateMachineStore::do_install_snapshot).
```

Source `databend-meta/crates/server/state-machine/src/impl_raft_state_machine.rs:30`

```rs
use log::info;
use openraft::OptionalSend;
use openraft::RaftSnapshotBuilder;
use openraft::storage::EntryResponder;
use openraft::storage::RaftStateMachine;
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/databend-meta`

Remote `git@github.com:databendlabs/databend-meta.git`

Revision `84ad247d07afd0b5492888535e4593e144d0d7a5` · use revision for version · Rust, Python

Repository owner `databendlabs` · License record `LICENSE`
