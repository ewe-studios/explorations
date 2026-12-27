# openraft-rt-monoio

monoio AsyncRuntime support for Openraft

Source `openraft/rt-monoio/Cargo.toml:1`. This page covers `rt-monoio` at `a327dcadfdf6`.

## Where the code lives

`rt-monoio/src/lib.rs`, `rt-monoio/src/mpsc.rs`, `rt-monoio/src/mutex.rs`, `rt-monoio/src/watch.rs`, `rt-monoio/src/instant.rs`, `rt-monoio/src/oneshot.rs`.

Selected declarations and module names in source order include `MonoioRuntime`, `MonoioMpsc`, `MonoioMpscSender`, `MonoioMpscReceiver`, `MonoioMpscWeakSender`, `TokioMutex`, `TokioWatch`, `TokioWatchSender`, `TokioWatchReceiver`, `TokioWatchRef`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["rt-monoio"] --> N2["Cargo.toml"] --> N3["openraft-rt-monoio"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft-rt`.

Declared dependencies include `openraft-rt`, `futures-util`, `local-sync`, `monoio`, `rand`, `tokio`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["openraft-rt-monoio"] --> N1["openraft-rt"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft-rt](13-openraft-rt.md) · `dependencies` · `../rt`
- [openraft / openraft-rt](13-openraft-rt.md) · `dev-dependencies` · `../rt`

## Source coverage

This directory contains 8 tracked paths outside nested package directories. The index found declarations in 6. The following files have the most matches. Counts include fields and test helpers.

- `rt-monoio/src/lib.rs` · 31 matches
- `rt-monoio/src/watch.rs` · 19 matches
- `rt-monoio/src/mpsc.rs` · 17 matches
- `rt-monoio/src/instant.rs` · 13 matches

## Read the implementation

Source `openraft/rt-monoio/src/lib.rs:38`

```rs
use std::future::Future;
use std::time::Duration;

use openraft_rt::AsyncRuntime;
```

Source `openraft/rt-monoio/src/mpsc.rs:5`

```rs
use std::future::Future;
use std::ops::RangeInclusive;

use futures_util::TryFutureExt;
```

Source `openraft/rt-monoio/src/lib.rs:42`

```rs
use openraft_rt::OptionalSend;

mod instant;
mod mpsc;
```

## Verification

**Integration check.** Resolve `openraft-rt` in the environment that builds `openraft-rt-monoio`. Record the version before comparing results across deployments.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](11-openraft-rt-sim.md)
