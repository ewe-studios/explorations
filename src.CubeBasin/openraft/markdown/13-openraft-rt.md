# openraft-rt

Async runtime abstraction traits for Openraft

Source `openraft/rt/Cargo.toml:1`. This page covers `rt` at `a327dcadfdf6`.

## Where the code lives

`rt/src/lib.rs`, `rt/src/mutex.rs`, `rt/src/instant.rs`, `rt/src/oneshot.rs`, `rt/src/select2.rs`, `rt/src/select3.rs`.

Selected declarations and module names in source order include `task_local`, `deterministic_rng`, `instant`, `mpsc`, `mutex`, `oneshot`, `testing`, `watch`, `async_runtime`, `cancel_handle`, `select2`, `select3`, `select4`, `select5`, `threaded`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["rt"] --> N2["Cargo.toml"] --> N3["openraft-rt"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft-macros`.

Other manifests here that declare this name include `openraft`, `openraft-rt-compio`, `openraft-rt-monoio`, `openraft-rt-sim`, `openraft-rt-tokio`, `tests-turmoil`.

Declared dependencies include `futures-channel`, `futures-util`, `openraft-macros`, `pin-project-lite`, `proptest`, `rand`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["openraft"] --> N1["openraft-rt"] --> N2["futures-channel"]
```

## Read the implementation

Source `openraft/rt/src/lib.rs:23`

```rs
mod async_runtime;
#[macro_use]
pub mod task_local;
mod cancel_handle;
```

Source `openraft/rt/src/lib.rs:27`

```rs
pub mod deterministic_rng;
pub mod instant;
pub mod mpsc;
pub mod mutex;
```

Source `openraft/rt/src/lib.rs:31`

```rs
pub mod oneshot;
mod select2;
mod select2_future;
mod select3;
```

## Verification

**Change impact.** Check the contract in `openraft` when changing `openraft-rt`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](14-tests-turmoil.md)
