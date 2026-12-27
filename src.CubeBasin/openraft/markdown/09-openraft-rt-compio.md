# openraft-rt-compio

compio AsyncRuntime support for Openraft

Source `openraft/rt-compio/Cargo.toml:1`. This page covers `rt-compio` at `a327dcadfdf6`.

## Where the code lives

`rt-compio/src/lib.rs`, `rt-compio/src/mpsc.rs`, `rt-compio/src/mutex.rs`, `rt-compio/src/watch.rs`, `rt-compio/src/oneshot.rs`, `rt-compio/src/idle_spin.rs`.

Selected declarations and module names in source order include `compio`, `futures`, `rand`, `CompioRuntime`, `CompioJoinError`, `CompioJoinHandle`, `BoxedFuture`, `Elapsed`, `FlumeMpsc`, `FlumeSender`, `FlumeWeakSender`, `FlumeReceiver`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["rt-compio"] --> N2["Cargo.toml"] --> N3["openraft-rt-compio"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft-macros`, `openraft-rt`.

Other manifests here that declare this name include `bench-compio-idle-spin`.

Declared dependencies include `openraft-macros`, `openraft-rt`, `compio`, `compio-executor`, `flume`, `futures`, `pin-project-lite`, `rand`, `see`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["bench-compio-idle-spin"] --> N1["openraft-rt-compio"] --> N2["openraft-macros"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft-macros](04-openraft-macros.md) · `dependencies` · `../macros`
- [openraft / openraft-rt](13-openraft-rt.md) · `dependencies` · `../rt`
- [openraft / openraft-rt](13-openraft-rt.md) · `dev-dependencies` · `../rt`

### Manifests that reference this package

- [openraft / bench-compio-idle-spin](16-bench-compio-idle-spin.md) · `dependencies` · `../../rt-compio`

## Source coverage

This directory contains 14 tracked paths outside nested package directories. The index found declarations in 6. The following files have the most matches. Counts include fields and test helpers.

- `rt-compio/src/lib.rs` · 43 matches
- `rt-compio/src/idle_spin.rs` · 30 matches
- `rt-compio/src/watch.rs` · 19 matches
- `rt-compio/src/mpsc.rs` · 15 matches

## Read the implementation

Source `openraft/rt-compio/src/lib.rs:1`

```rs
use std::fmt::Debug;
use std::fmt::Display;
use std::fmt::Error;
use std::fmt::Formatter;
```

Source `openraft/rt-compio/src/lib.rs:5`

```rs
use std::future::Future;
use std::pin::Pin;
use std::task::Context;
use std::task::Poll;
```

Source `openraft/rt-compio/src/lib.rs:9`

```rs
use std::time::Duration;

pub use compio;
use compio_executor::JoinError;
```

## Verification

**Change impact.** Check the contract in `bench-compio-idle-spin` when changing `openraft-rt-compio`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](10-openraft-rt-monoio.md)
