# openraft-rt-sim

Deterministic simulated AsyncRuntime for testing Openraft

Source `openraft/rt-sim/Cargo.toml:1`. This page covers `rt-sim` at `a327dcadfdf6`.

## Where the code lives

`rt-sim/src/lib.rs`, `rt-sim/src/join.rs`, `rt-sim/src/sleep.rs`, `rt-sim/src/watch.rs`, `rt-sim/src/instant.rs`, `rt-sim/src/runtime.rs`.

Selected declarations and module names in source order include `instant`, `join`, `runtime`, `schedule`, `sim_log`, `sleep`, `timeout`, `watch`, `SimJoinError`, `SimJoinHandle`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["rt-sim"] --> N2["Cargo.toml"] --> N3["openraft-rt-sim"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft-rt`, `openraft-rt-tokio`.

Other manifests here that declare this name include `openraft-memstore`, `tests`.

Declared dependencies include `openraft-rt`, `openraft-rt-tokio`, `pin-project-lite`, `rand`, `tokio`, `tracing`, `tracing-subscriber`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["openraft-memstore"] --> N1["openraft-rt-sim"] --> N2["openraft-rt"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft-rt-tokio](12-openraft-rt-tokio.md) · `dependencies` · `../rt-tokio`
- [openraft / openraft-rt](13-openraft-rt.md) · `dependencies` · `../rt`
- [openraft / openraft-rt](13-openraft-rt.md) · `dev-dependencies` · `../rt`

### Manifests that reference this package

- [openraft / openraft-memstore](46-openraft-memstore.md) · `dependencies` · `../../rt-sim`
- [openraft / tests](15-tests.md) · `dependencies` · `../rt-sim`

## Source coverage

This directory contains 21 tracked paths outside nested package directories. The index found declarations in 19. The following files have the most matches. Counts include fields and test helpers.

- `rt-sim/src/watch.rs` · 48 matches
- `rt-sim/src/executor/state.rs` · 34 matches
- `rt-sim/src/runtime.rs` · 33 matches
- `rt-sim/src/instant.rs` · 18 matches

## Read the implementation

Source `openraft/rt-sim/src/lib.rs:3`

```rs
mod executor;
mod instant;
mod join;
mod runtime;
```

Source `openraft/rt-sim/src/join.rs:3`

```rs
use std::any::Any;
use std::fmt;
use std::future::Future;
use std::panic::AssertUnwindSafe;
```

Source `openraft/rt-sim/src/lib.rs:7`

```rs
mod schedule;
#[cfg(feature = "sim-log")]
mod sim_log;
mod sleep;
```

## Verification

Start with `rt-sim/src/executor/shared/shared_test.rs`, `rt-sim/tests/buffered_receiver.rs`, `rt-sim/tests/determinism.rs`, `rt-sim/tests/suite.rs`.

**Change impact.** Check the contract in `openraft-memstore` when changing `openraft-rt-sim`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](12-openraft-rt-tokio.md)
