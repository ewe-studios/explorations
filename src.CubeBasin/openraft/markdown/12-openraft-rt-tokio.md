# openraft-rt-tokio

Tokio runtime implementation for Openraft

Source `openraft/rt-tokio/Cargo.toml:1`. This page covers `rt-tokio` at `a327dcadfdf6`.

## Where the code lives

`rt-tokio/src/lib.rs`, `rt-tokio/src/mpsc.rs`, `rt-tokio/src/mutex.rs`, `rt-tokio/src/watch.rs`, `rt-tokio/src/instant.rs`, `rt-tokio/src/oneshot.rs`.

Selected declarations and module names in source order include `instant`, `mpsc`, `mutex`, `oneshot`, `watch`, `TokioRuntime`, `TokioMpsc`, `TokioMpscSender`, `TokioMpscReceiver`, `TokioMpscWeakSender`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["rt-tokio"] --> N2["Cargo.toml"] --> N3["openraft-rt-tokio"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft-rt`.

Other manifests here that declare this name include `openraft`, `openraft-rt-sim`, `openraft-memstore`, `tests-turmoil`.

Declared dependencies include `openraft-rt`, `tokio`, `futures-util`, `rand`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["openraft"] --> N1["openraft-rt-tokio"] --> N2["openraft-rt"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft-rt](13-openraft-rt.md) · `dependencies` · `../rt`
- [openraft / openraft-rt](13-openraft-rt.md) · `dev-dependencies` · `../rt`

### Manifests that reference this package

- [openraft / openraft-membership](05-openraft-membership.md) · `dev-dependencies` · `../rt-tokio`
- [openraft / openraft-memstore](46-openraft-memstore.md) · `dependencies` · `../../rt-tokio`
- [openraft / openraft-rt-sim](11-openraft-rt-sim.md) · `dependencies` · `../rt-tokio`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../rt-tokio`
- [openraft / openraft](08-openraft.md) · `dev-dependencies` · `../rt-tokio`
- [openraft / tests-turmoil](14-tests-turmoil.md) · `dependencies` · `../rt-tokio`

## Source coverage

This directory contains 8 tracked paths outside nested package directories. The index found declarations in 6. The following files have the most matches. Counts include fields and test helpers.

- `rt-tokio/src/lib.rs` · 30 matches
- `rt-tokio/src/mpsc.rs` · 17 matches
- `rt-tokio/src/watch.rs` · 16 matches
- `rt-tokio/src/instant.rs` · 13 matches

## Read the implementation

Source `openraft/rt-tokio/src/lib.rs:1`

```rs
use std::future::Future;
use std::time::Duration;

use openraft_rt::AsyncRuntime;
```

Source `openraft/rt-tokio/src/mpsc.rs:1`

```rs
use std::future::Future;
use std::ops::RangeInclusive;

use futures_util::TryFutureExt;
```

Source `openraft/rt-tokio/src/lib.rs:5`

```rs
use openraft_rt::OptionalSend;

mod instant;
mod mpsc;
```

## Verification

**Change impact.** Check the contract in `openraft` when changing `openraft-rt-tokio`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](13-openraft-rt.md)
