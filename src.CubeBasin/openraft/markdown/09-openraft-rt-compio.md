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
