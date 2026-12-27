# databend-meta-plugin-semaphore

A semaphore impl based on distributed meta-service

Source `databend/src/meta/plugins/semaphore/Cargo.toml:1`. This page covers `src/meta/plugins/semaphore` at `7b08e8480d1c`.

## Where the code lives

`src/meta/plugins/semaphore/src/lib.rs`, `src/meta/plugins/semaphore/src/semaphore.rs`, `src/meta/plugins/semaphore/src/queue/mod.rs`, `src/meta/plugins/semaphore/src/errors/mod.rs`, `src/meta/plugins/semaphore/src/storage/mod.rs`, `src/meta/plugins/semaphore/src/acquirer/mod.rs`.

Selected declarations and module names in source order include `acquirer`, `errors`, `PermitSeq`, `semaphore`, `storage`, `Semaphore`, `event_desc`, `semaphore_queue`, `acquire_error`, `acquirer_closed`, `connection_closed`, `early_removed`, `either`, `processor_error`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/meta/plugins/semaphore"] --> N2["Cargo.toml"] --> N3["databend-meta-plugin-semaphore"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta-runtime`.

Other manifests here that declare this name include `databend-meta-binaries`, `databend-common-meta-store`, `databend-query`.

Declared dependencies include `codeq`, `databend-meta-client`, `databend-meta-runtime`, `display-more`, `futures`, `itertools`, `log`, `seq-marked`, `thiserror`, `tokio`, `tonic`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-binaries"] --> N1["databend-meta-plugin-semaphore"] --> N2["codeq"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-meta-runtime](43-databend-meta-runtime.md) · `dependencies` · `src/meta/runtime`

### Manifests that reference this package

- [databend / databend-common-meta-store](46-databend-common-meta-store.md) · `dependencies` · `src/meta/plugins/semaphore`
- [databend / databend-meta-binaries](36-databend-meta-binaries.md) · `dependencies` · `src/meta/plugins/semaphore`
- [databend / databend-query](62-databend-query.md) · `dependencies` · `src/meta/plugins/semaphore`

## Source coverage

This directory contains 28 tracked paths outside nested package directories. The index found declarations in 25. The following files have the most matches. Counts include fields and test helpers.

- `src/meta/plugins/semaphore/src/acquirer/acquirer.rs` · 35 matches
- `src/meta/plugins/semaphore/src/semaphore.rs` · 22 matches
- `src/meta/plugins/semaphore/src/acquirer/stat.rs` · 22 matches
- `src/meta/plugins/semaphore/src/queue/semaphore_queue.rs` · 17 matches

## Read the implementation

Source `databend/src/meta/plugins/semaphore/src/lib.rs:158`

```rs
use acquirer::Permit;

pub mod acquirer;
pub mod errors;
```

Source `databend/src/meta/plugins/semaphore/src/semaphore.rs:15`

```rs
use std::fmt;
use std::sync::Arc;
use std::time::Duration;
use std::time::SystemTime;
```

Source `databend/src/meta/plugins/semaphore/src/lib.rs:162`

```rs
mod meta_event_subscriber;
mod queue;
mod semaphore;
mod storage;
```

## Verification

Start with `src/meta/plugins/semaphore/tests/it/grpc_semaphore.rs`, `src/meta/plugins/semaphore/tests/it/main.rs`.

**Change impact.** Check the contract in `databend-meta-binaries` when changing `databend-meta-plugin-semaphore`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](72-databend-common-ast-visit-derive.md)
