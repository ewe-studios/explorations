# databend-meta-client-base

Foundational types with minimal dependencies for the databend-meta service.

Source `databend-meta/crates/client/base/Cargo.toml:1`. This page covers `crates/client/base` at `84ad247d07af`.

## Where the code lives

`crates/client/base/src/lib.rs`, `crates/client/base/src/node.rs`, `crates/client/base/src/time.rs`, `crates/client/base/src/with.rs`, `crates/client/base/src/change.rs`, `crates/client/base/src/seq_num.rs`.

Selected declarations and module names in source order include `flexible_timestamp`, `node`, `normalize_meta`, `time`, `change`, `endpoint`, `invalid_reply`, `meta_spec`, `operation`, `seq_num`, `upsert_kv`, `with`, `Node`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/client/base"] --> N2["Cargo.toml"] --> N3["databend-meta-client-base"]
```

## Dependency boundary

Other manifests here that declare this name include `databend-meta-client-types`.

Declared dependencies include `anyerror`, `deepsize`, `derive_more`, `display-more`, `map-api`, `serde`, `state-machine-api`, `thiserror`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-client-types"] --> N1["databend-meta-client-base"] --> N2["anyerror"]
```

## Read the implementation

Source `databend-meta/crates/client/base/src/lib.rs:20`

```rs
mod change;
mod endpoint;
pub mod flexible_timestamp;
mod invalid_reply;
```

Source `databend-meta/crates/client/base/src/node.rs:15`

```rs
use std::fmt;

use serde::Deserialize;
use serde::Serialize;
```

Source `databend-meta/crates/client/base/src/lib.rs:24`

```rs
mod meta_spec;
mod operation;
mod seq_num;
mod upsert_kv;
```

## Verification

Start with `crates/client/base/src/meta_spec.rs`.

**Change impact.** Check the contract in `databend-meta-client-types` when changing `databend-meta-client-base`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](05-databend-meta-client.md)
